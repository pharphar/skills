"""Vurder en robots.txt for en liste af bots efter Googles regler."""
from __future__ import annotations

import re

# Som hos Google deler kun CR og LF linjer (str.splitlines deler også ved fx U+2028).
_LINJESKIFT = re.compile(r"\r\n|\r|\n")


def _regex_fra_regel(regel: str):
    """Oversæt en Allow/Disallow-regel til et regulært udtryk forankret i starten af stien."""
    dele = ["^"]
    slut = len(regel) - 1
    for i, tegn in enumerate(regel):
        if tegn == "*":
            if dele[-1] != ".*":
                dele.append(".*")
        elif tegn == "$" and i == slut:
            dele.append(r"\Z")
        else:
            dele.append(re.escape(tegn))
    return re.compile("".join(dele), re.DOTALL)


def _parse(robots_tekst: str):
    """Inddel teksten i grupper (navn i små bogstaver -> liste af (slags, regel, mønster)) og sitemaps.

    Et navn får en gruppe, så snart det står i en User-agent-linje, også uden regler.
    Som hos Google bruges gruppen så alligevel, og alt er tilladt.
    """
    grupper = {}
    sitemaps = []
    aktuelle = []
    set_regler = False
    for linje in _LINJESKIFT.split(robots_tekst.replace("\ufeff", "")):
        linje = linje.split("#", 1)[0].strip()
        if not linje or ":" not in linje:
            continue
        navn, _, værdi = linje.partition(":")
        direktiv = navn.strip().lower()
        værdi = værdi.strip()
        if direktiv == "user-agent":
            if set_regler:
                aktuelle = []
                set_regler = False
            lille = værdi.lower()
            if lille and lille not in aktuelle:
                aktuelle.append(lille)
                grupper.setdefault(lille, [])
        elif direktiv in ("allow", "disallow"):
            if not aktuelle:
                continue
            set_regler = True
            if værdi:  # Tom Disallow: (eller Allow:) betyder intet.
                regel = (direktiv, værdi, _regex_fra_regel(værdi))
                for n in aktuelle:
                    grupper[n].append(regel)
        elif direktiv == "sitemap":
            if værdi:
                sitemaps.append(værdi)
    return grupper, sitemaps


def _lukket(regler: list, sti: str) -> bool:
    """Sand hvis stien er forbudt: længste matchende regel vinder, ved lige lang vinder Allow."""
    bedste = None
    for slags, regel, mønster in regler:
        if mønster.match(sti):
            længde = len(regel)
            if bedste is None or længde > bedste[0] or (længde == bedste[0] and slags == "allow"):
                bedste = (længde, slags == "allow")
    return bedste is not None and not bedste[1]


def vurder(robots_tekst: str, bots: list, sti: str = "/") -> dict:
    """Vurder robots_tekst for hver bot ved stien sti.

    Returnerer {"alle_lukket": bool, "bots": [{"navn", "ejer", "slags", "status"}],
    "sitemaps": [str]}. Status er "lukket", "delvist" eller "åben".
    """
    grupper, sitemaps = _parse(robots_tekst)
    stjerne = grupper.get("*", [])
    alle_lukket = _lukket(stjerne, "/") and _lukket(stjerne, "/en/side/dybt/inde")
    ud_bots = []
    for bot in bots:
        navn = bot["navn"]
        egen = grupper.get(navn.lower())
        regler = egen if egen is not None else stjerne
        if _lukket(regler, sti):
            status = "lukket"
        elif egen is not None and any(slags == "disallow" for slags, _, _ in egen):
            status = "delvist"
        else:
            status = "åben"
        ud_bots.append({"navn": navn, "ejer": bot["ejer"], "slags": bot["slags"], "status": status})
    return {"alle_lukket": alle_lukket, "bots": ud_bots, "sitemaps": sitemaps}
