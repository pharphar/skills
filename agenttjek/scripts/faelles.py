"""Fælles hjælp til agenttjek-scripts.

- laes_tekst / skriv_tekst / laes_json / skriv_json: altid UTF-8, også på Windows.
- normaliser: samler mellemrum, hårde mellemrum og usynlige tegn, til citattjek.
- antal_ord: ord med mindst ét bogstav eller tal.
- html_til_tekst / analyser_html: siden, som en AI-assistent ser den uden
  JavaScript (uden script, style, noscript, svg, template og head; overskrifter,
  afsnit, lister og tabeller på hver sin linje; alt-tekst som [billede: ...];
  tel: og mailto: i parentes efter linkteksten).

Kun Pythons standardbibliotek, Python 3.8+.
"""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

USYNLIGE = "\u00ad\u200b\u200c\u200d\u2060\ufeff"  # blød bindestreg og tegn uden bredde
_USYNLIGE_RE = re.compile("[" + USYNLIGE + "]")
_MELLEMRUM_RE = re.compile(r"\s+")


# ---------- filer ----------

def laes_tekst(sti) -> str:
    """Læser en tekstfil som UTF-8 (en evt. BOM fjernes)."""
    return Path(sti).read_text(encoding="utf-8-sig")


def skriv_tekst(sti, tekst: str) -> None:
    """Skriver tekst som UTF-8 med \\n som linjeskift og laver mapperne, der mangler."""
    sti = Path(sti)
    sti.parent.mkdir(parents=True, exist_ok=True)
    with open(sti, "w", encoding="utf-8", newline="\n") as f:
        f.write(tekst)


def laes_json(sti):
    return json.loads(laes_tekst(sti))


def skriv_json(sti, data) -> None:
    skriv_tekst(sti, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


# ---------- tekst ----------

def normaliser(tekst: str) -> str:
    """Til citattjek: fjerner bløde bindestreger og usynlige tegn og samler alle
    slags mellemrum (også hårde mellemrum og linjeskift) til ét mellemrum.
    Store og små bogstaver bevares."""
    tekst = _USYNLIGE_RE.sub("", tekst or "")
    return _MELLEMRUM_RE.sub(" ", tekst).strip()


def antal_ord(tekst: str) -> int:
    """Antal ord: dele adskilt af mellemrum med mindst ét bogstav eller tal."""
    return sum(1 for d in (tekst or "").split() if any(t.isalnum() for t in d))


# ---------- HTML ----------

SKJULTE = {"script", "style", "noscript", "svg", "template", "head"}
BLOKKE = {
    "address", "article", "aside", "blockquote", "body", "br", "caption", "dd", "details",
    "dialog", "div", "dl", "dt", "fieldset", "figcaption", "figure", "footer", "form",
    "header", "hr", "html", "legend", "main", "nav", "ol", "p", "pre", "section",
    "summary", "table", "tbody", "tfoot", "thead", "ul",
}
OVERSKRIFTER = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}


class _Laeser(HTMLParser):
    def __init__(self, base: str = ""):
        super().__init__(convert_charrefs=True)
        self.base = base or ""
        self.dele = []          # tekststykker; "\n" betyder ny linje
        self.skjult = []        # åbne skjulte elementer (stak)
        self.titel = ""
        self._i_titel = False
        self._titel_dele = []
        self._jsonld = None
        self.jsonld = []
        self.links = []
        self._link = None       # [href, tekstdele]
        self.mikrodata_typer = []
        self.mikrodata_aabningstider = False
        self._celler = 0

    # hjælp
    def _skriv(self, tekst: str) -> None:
        self.dele.append(tekst)
        if self._link is not None:
            self._link[1].append(tekst)

    def _linje(self) -> None:
        self.dele.append("\n")

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag == "body" and "head" in self.skjult:
            del self.skjult[self.skjult.index("head"):]
        if tag == "base" and a.get("href"):
            self.base = urljoin(self.base, a["href"])
        if a.get("itemtype"):
            for t in a["itemtype"].split():
                self.mikrodata_typer.append(t.rstrip("/").rsplit("/", 1)[-1])
        if a.get("itemprop", "").lower() in ("openinghours", "openinghoursspecification"):
            self.mikrodata_aabningstider = True
        if tag == "title" and "svg" not in self.skjult and not self.titel:
            self._i_titel = True
            self._titel_dele = []
        if tag == "script" and "ld+json" in a.get("type", "").lower():
            self._jsonld = []
        if tag in SKJULTE:
            self.skjult.append(tag)
            return
        if self.skjult:
            return
        if tag in OVERSKRIFTER:
            self._linje()
            self.dele.append("#" * OVERSKRIFTER[tag] + " ")
        elif tag == "li":
            self._linje()
            self.dele.append("- ")
        elif tag == "tr":
            self._linje()
            self._celler = 0
        elif tag in ("td", "th"):
            if self._celler:
                self.dele.append(" | ")
            self._celler += 1
        elif tag in BLOKKE:
            self._linje()
        elif tag == "img":
            alt = normaliser(a.get("alt", ""))
            if alt:
                self._skriv(" [billede: %s] " % alt)
        elif tag == "a" and a.get("href") is not None:
            self._link = [a["href"].strip(), []]

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in SKJULTE or tag in ("a", "title", "script"):
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "title" and self._i_titel:
            self._i_titel = False
            self.titel = normaliser("".join(self._titel_dele))
        if tag == "script" and self._jsonld is not None:
            self.jsonld.append("".join(self._jsonld))
            self._jsonld = None
        if tag in SKJULTE:
            if tag in self.skjult:
                idx = len(self.skjult) - 1 - self.skjult[::-1].index(tag)
                del self.skjult[idx:]
            return
        if self.skjult:
            return
        if tag == "a" and self._link is not None:
            href, dele = self._link
            self._link = None
            tekst = normaliser("".join(dele))
            lav = href.lower()
            if lav.startswith("tel:") or lav.startswith("mailto:"):
                self.dele.append(" (%s)" % href)
                self.links.append((href, tekst))
            else:
                self.links.append((urljoin(self.base, href), tekst))
        elif tag in OVERSKRIFTER or tag in BLOKKE or tag in ("li", "tr"):
            self._linje()

    def handle_data(self, data):
        if self._i_titel:
            self._titel_dele.append(data)
        if self._jsonld is not None:
            self._jsonld.append(data)
        if self.skjult:
            return
        # linjeskift i kildekoden er bare mellemrum; nye linjer kommer fra tags
        self._skriv(data.replace("\r", " ").replace("\n", " "))

    def tekst(self) -> str:
        linjer = []
        for linje in "".join(self.dele).split("\n"):
            linje = normaliser(linje)
            if linje and not re.fullmatch(r"#+|-|\|", linje):
                linjer.append(linje)
        return "\n".join(linjer)


def _schema(jsonld_blokke):
    """Typer øverst i JSON-LD (også i @graph) og om der står åbningstider et sted."""
    typer, aabningstider = [], False

    def har_tider(x):
        if isinstance(x, dict):
            if "openingHours" in x or "openingHoursSpecification" in x:
                return True
            return any(har_tider(v) for v in x.values())
        if isinstance(x, list):
            return any(har_tider(v) for v in x)
        return False

    for blok in jsonld_blokke:
        rent = re.sub(r"^\s*(<!--|//\s*<!\[CDATA\[)|(-->|//\s*\]\]>)\s*$", "", blok.strip())
        try:
            data = json.loads(rent)
        except ValueError:
            continue
        aabningstider = aabningstider or har_tider(data)
        emner = data if isinstance(data, list) else [data]
        for emne in list(emner):
            if isinstance(emne, dict) and isinstance(emne.get("@graph"), list):
                emner.extend(emne["@graph"])
        for emne in emner:
            if not isinstance(emne, dict):
                continue
            t = emne.get("@type")
            for navn in (t if isinstance(t, list) else [t]):
                if isinstance(navn, str) and navn and navn not in typer:
                    typer.append(navn)
    return typer, aabningstider


def analyser_html(html: str, base: str = "") -> dict:
    """Læser HTML som en AI-assistent uden JavaScript.

    Giver {"tekst", "titel", "links": [(adresse, linktekst)], "schema_typer",
    "schema_aabningstider"}. Links er gjort absolutte ud fra `base`.
    """
    laeser = _Laeser(base)
    try:
        laeser.feed(html or "")
        laeser.close()
    except Exception:  # meget ødelagt HTML: brug det, vi nåede
        pass
    typer, tider = _schema(laeser.jsonld)
    for t in laeser.mikrodata_typer:
        if t and t not in typer:
            typer.append(t)
    return {
        "tekst": laeser.tekst(),
        "titel": laeser.titel,
        "links": laeser.links,
        "schema_typer": typer,
        "schema_aabningstider": tider or laeser.mikrodata_aabningstider,
    }


def html_til_tekst(html: str) -> str:
    """Teksten fra en HTML-side, som en AI-assistent ser den uden JavaScript."""
    return analyser_html(html)["tekst"]
