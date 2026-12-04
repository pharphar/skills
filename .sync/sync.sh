#!/bin/zsh
# Copies skills into this repo and pushes them to GitHub.
# Sources:
#   - every folder with a SKILL.md in ~/.claude/skills (except "synced", which holds Anthropic's own skills)
#   - the Hermes skills listed in .sync/hermes-allowlist
# Skills deleted locally stay in the repo; remove them from the repo by hand.
set -u
setopt null_glob

REPO="${0:A:h:h}"
log() { print -r -- "$(date '+%Y-%m-%d %H:%M:%S') $*"; }
notify() { /usr/bin/osascript -e "display notification \"$1\" with title \"Skills-sync\"" >/dev/null 2>&1 || true; }

# Give a skill that is being written right now time to land (launchd starts us on folder changes).
[[ "${1:-}" == "--wait" ]] && sleep 30

cd "$REPO" || { log "Repo not found: $REPO"; exit 1; }

if ! git pull -q --rebase; then
  log "git pull failed, skipping this run"; notify "git pull fejlede. Se ~/Library/Logs/skills-sync.log"; exit 1
fi

copy_skill() {
  local src="$1" name="$2"
  [[ -f "$src/SKILL.md" ]] || return 0
  rsync -a --delete --exclude .DS_Store --exclude .git --exclude __pycache__ "$src/" "$REPO/$name/"
}

for dir in "$HOME/.claude/skills"/*(-/); do
  [[ "${dir:t}" == "synced" ]] && continue
  copy_skill "$dir" "${dir:t}"
done

while IFS= read -r line; do
  line="${line%%#*}"; line="${line// /}"
  [[ -z "$line" ]] && continue
  copy_skill "$HOME/.hermes/skills/$line" "${line:t}"
done < "$REPO/.sync/hermes-allowlist"

/usr/bin/python3 -I "$REPO/.sync/readme.py" "$REPO"

git add -A
if git diff --cached --quiet; then
  log "No changes"; exit 0
fi

# The repo is public: refuse to push anything that looks like a key or password.
SECRET_RE='(sk-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|xox[abprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(api[_-]?key|secret|password|passwd|token)["'"'"']?[[:space:]]*[:=][[:space:]]*["'"'"'][A-Za-z0-9_/+=-]{16,})'
hits=$(git diff --cached -U0 --no-color | grep -E '^\+[^+]' | grep -iE -- "$SECRET_RE" | head -5)
if [[ -n "$hits" ]]; then
  files=$(git diff --cached --name-only | tr '\n' ' ')
  git reset -q
  log "STOPPED: possible secret in staged changes ($files):"; print -r -- "$hits" | cut -c1-160
  notify "Stoppet: en skill ser ud til at indeholde en nøgle eller adgangskode. Intet er sendt."
  exit 1
fi

added=$(git diff --cached --name-only --diff-filter=A | grep '/SKILL.md$' | cut -d/ -f1 | tr '\n' ' ')
changed=$(git diff --cached --name-only | grep -v '^README.md$' | cut -d/ -f1 | sort -u | grep -vxF -f <(print -l ${=added}) | tr '\n' ' ')
msg="Sync skills"
[[ -n "$added" ]] && msg="$msg, added: ${added% }"
[[ -n "$changed" ]] && msg="$msg, updated: ${changed% }"

git commit -q -m "$msg"
if git push -q; then
  log "$msg"
  [[ -n "$added" ]] && notify "Ny skill lagt på GitHub: ${added% }"
else
  log "git push failed"; notify "git push fejlede. Se ~/Library/Logs/skills-sync.log"; exit 1
fi
