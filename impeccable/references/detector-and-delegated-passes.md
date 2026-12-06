# Detector runs and delegated Impeccable passes (local practice)

## Running the detector on a static site
1. Build first, then scan the built HTML files explicitly: `impeccable detect site/*.html site/sub/*.html --no-advisory`. A directory scan can report only `.css/.js` files with regex matching ("3 files scanned with regex matching only"), which looks like 0 findings but runs no element rules.
2. Silent output with exit 0 on explicit HTML files = clean. Get a per-rule tally with `... | grep -oE '^\s+\[[a-z-]+\]' | sort | uniq -c`; it is the quickest way to brief a fix pass.
3. URL scanning needs a Chromium browser (set IMPECCABLE_BROWSER); without it, contrast and other rendered rules are only covered by the HTML scan, so say so in the report.
4. Client-chosen palette flagged by a saturated-pattern rule (e.g. cream-palette): keep it (the brief wins) and suppress it with `impeccable ignores` in the project's `.impeccable/config.json`, and note the exception in PRODUCT.md.

## Delegating a fix pass to a subagent
- Brief with: rule tally, edit-only-sources rule (src/ + CSS/JS, then rebuild), "delete kickers from source, don't hide via CSS", contrast target 4.5:1 with a darker text token while brand colour stays on fills, keep-list (client choices), and require a git commit.
- Detector 0 is not a visual pass. Always screenshot key pages yourself afterwards at 1280 and 390: subagents leave layout bugs no rule catches (e.g. a hero CTA stranded in an empty right column).

## Visual verification pitfalls
- Copy each `capture_screenshot()` to a unique filename before the next capture; the helper reuses one path, so a batch only shows the last image.
- Set the viewport explicitly (`Emulation.setDeviceMetricsOverride` 1280x800) before judging layout; the default headless viewport is tiny.
- After editing JS/CSS, disable cache (`Network.setCacheDisabled`) or reload with ignoreCache; otherwise the stale file makes a fixed bug look unfixed.
- Scroll-triggered reveal/unveil effects: use `rootMargin: 0, threshold: 0` for elements that can sit at the fold; a negative bottom rootMargin leaves an above-the-fold image stuck half-clipped on load.
