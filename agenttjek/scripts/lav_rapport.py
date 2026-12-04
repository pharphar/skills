#!/usr/bin/env python3
"""Tjek svar.json fra agenttjekket, og lav rapport.html.

Brug:
  python3 lav_rapport.py <kørselsmappe>

Kørselsmappen er den, hent.py lavede (sider/ og fakta.json), med svar.json fra modellen.
Er der fejl i svar.json, skrives en nummereret dansk liste, og intet skrives (exit 1).
Ellers skrives rapport.html i kørselsmappen (exit 0). Forkert brug giver exit 2.
Kun standardbiblioteket, Python 3.8+, Windows og macOS.
"""
from __future__ import annotations

import html as _html
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

for _stroem in (sys.stdout, sys.stderr):
    try:
        _stroem.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError, OSError):
        pass

SKILL = Path(__file__).resolve().parent.parent
SPOERGSMAAL_FIL = SKILL / "spoergsmaal.md"
BOTS_FIL = SKILL / "bots.json"

STATUSSER = ("grøn", "gul", "rød", "grå")
KLASSE = {"grøn": "groen", "gul": "gul", "rød": "roed", "grå": "graa"}
MAKS_SVAR = 45
MAKS_RAAD = 30
MIN_CITAT = 3
MAKS_CITAT = 40
MAKS_PUNKTER = 6

# ---------- Faste tekster i rapporten (samlet her, så de kan rettes ét sted) ----------

TEKSTER = {
    "overtitel": "Agenttjek af jeres hjemmeside",
    "titel": "Kan en AI-assistent svare for jer?",
    "konklusion": "En AI-assistent fandt svaret på {groenne} af {i_alt} spørgsmål på jeres hjemmeside.",
    # Ticket 10, punkt 2: lige efter hovedlinjen, når der er røde eller gule svar. Ingen sammenligning med andre.
    "graense": ("Der er ingen fast grænse for, hvor mange svar assistenten skal finde. "
                "Det vigtigste er de røde og gule svar, som I selv kan rette."),
    "gule": "Ved {antal} spørgsmål var svaret kun delvist eller uklart.",
    "roede": "Ved {antal} spørgsmål fandt den ikke noget svar.",
    "graa": "{Antal} spørgsmål passer ikke til jer.",
    # Når ingen sider kunne læses (rettelse 7): står i toppen i stedet for "fandt svaret på 0 af 10"
    "konklusion_ulaest": "Vi kunne ikke læse jeres hjemmeside, da vi prøvede, og det kan AI-assistenterne måske heller ikke.",
    "ulaest_alle_lukket": ("Jeres robots.txt (en fil på hjemmesiden, der fortæller programmer, hvad de må hente) "
                           "lukker alle programmer ude, også AI-assistenterne."),
    # Når * lukker alt, men nogle bots har deres egen regel, der åbner (ticket 09, punkt 1)
    "ulaest_alle_lukket_undtagen": ("Jeres robots.txt (en fil på hjemmesiden, der fortæller programmer, hvad de må hente) "
                                    "lukker alle programmer ude, også os. Kun {navne} har en egen regel, der giver adgang."),
    "ulaest_afvist": "Jeres hjemmeside afviste vores besøg. Den afviser måske også AI-assistenterne.",
    "ulaest_fejl": "Vi kunne ikke hente jeres forside: {grund}.",
    "ulaest_fejl_ukendt": "Vi kunne ikke hente jeres forside.",
    "roed_ulaest": "Assistenten kunne ikke læse jeres hjemmeside, så den fandt intet svar.",
    "ikke_tjekket": "Det har vi ikke kunnet tjekke, fordi vi ikke kunne læse jeres hjemmeside.",
    "intro": ("Vi stillede en AI-assistent en række typiske kundespørgsmål, "
              "og den måtte kun svare ud fra jeres egen hjemmeside. Når den fandt et svar, viser vi "
              "citatet fra jeres side, og vi har tjekket, at det står ordret der."),
    # Ticket 10, punkt 1: derfor kunne vi få svar, selv om robots.txt lukker nogle AI-bots ude.
    "intro_eget_program": ("Vi hentede siderne med vores eget program og gav dem til assistenten. AI-firmaerne henter siderne med deres egne "
                           "programmer, og dem kan jeres hjemmeside sige nej til. Det betyder, at en kundes "
                           "assistent kan få et andet resultat."),
    # Ticket 11, punkt 3: intet læst. Toppen uden sætningen om citater, og spørgsmålene som en enkel liste.
    "intro_ulaest": "Vi stillede en AI-assistent en række typiske kundespørgsmål, og den måtte kun svare ud fra jeres egen hjemmeside.",
    "spm_ulaest": ("Assistenten kunne ikke svare på nogen af disse spørgsmål, og det kan en kundes assistent måske heller ikke. "
                   "Derfor står de alle som røde."),
    "tjek_proevede": "Vi prøvede at hente jeres hjemmeside den {dato}.",
    "goer_titel": "Det kan I gøre",
    "goer_tom": ("Vi har ingen råd denne gang. Assistenten fandt svar på alle spørgsmål, "
                 "og jeres side lukker ikke AI-assistenter ude."),
    "goer_tom_ukendt": "Vi har ingen råd denne gang. Assistenten fandt svar på alle spørgsmål.",
    "spm_titel": "Spørgsmålene",
    "spm_intro": ("Grøn betyder, at svaret står klart på jeres side. Gul betyder, at svaret kun står delvist eller uklart, "
                  "eller at to sider siger noget forskelligt. Rød betyder, at svaret ikke står på de sider, "
                  "assistenten kunne læse. Grå betyder, at spørgsmålet ikke passer til jer."),
    "maerke": {"grøn": "Grøn", "gul": "Gul", "rød": "Rød", "grå": "Grå"},
    "roed_standard": "Assistenten fandt ikke svaret på de sider, den kunne læse.",
    "fold_citat": "Se citatet",
    "fold_citater": "Se citaterne",
    "fold_og_raad": " og rådet",
    "fold_raad": "Se rådet",
    "fra_siden": "Fra siden",
    "raad": "Råd:",
    "alle_spm": "alle spørgsmålene",  # i parentes efter et råd, der gælder alle spørgsmål
    "bots_titel": "Sådan ser AI-assistenterne jeres side",
    "bots_intro": ("AI-firmaerne bruger små programmer, såkaldte bots, til at hente jeres sider. "
                   "I robots.txt (en fil på hjemmesiden, der fortæller programmer, hvad de må hente) "
                   "kan I bede hver bot om at holde sig væk. Der er tre slags bots."),
    "bots_lukket": "Jeres robots.txt lukker {navne} ude. De andre AI-bots, vi kender, må gerne hente jeres sider.",
    "bots_delvist": "{navne} må hente forsiden, men ikke alle sider.",
    "bots_alle_aabne": "Jeres robots.txt giver alle de AI-bots, vi kender, lov til at hente jeres sider.",
    "bots_alle_lukket": "Jeres robots.txt lukker alle programmer ude, også alle AI-bots. Derfor har vi ikke hentet nogen sider.",
    "bots_alle_lukket_undtagen": ("Jeres robots.txt lukker alle programmer ude undtagen de bots, der har deres egen regel: "
                                  "{navne}. Derfor har vi ikke hentet nogen sider."),
    "bots_ingen_robots": "Jeres hjemmeside har ingen robots.txt, så alle bots må hente den.",
    "bots_ukendt": "Vi kunne ikke læse jeres robots.txt, da vi prøvede, så vi ved ikke, om den lukker AI-bots ude.",
    "slags": {
        "bruger": ("Henter siden for en kunde",
                   "Når en kunde beder sin AI-assistent om at læse jeres side, er det disse bots, der henter den. "
                   "Flere af firmaerne skriver, at de ikke altid følger robots.txt her, fordi kunden selv har bedt om siden."),
        "søgning": ("Søgning",
                    "De samler jeres sider, så AI-assistenterne kan finde og linke til jer, når kunder søger."),
        "træning": ("Træning", "Her kan I sige nej til, at AI-firmaerne træner deres modeller på jeres tekst."),
    },
    "status": {"åben": "Åben", "lukket": "Lukket", "delvist": "Delvist lukket", "ukendt": "Ukendt"},
    # Ticket 10, punkt 4: mærket siger, hvad lukket betyder. Kun en lukket bruger-bot er rød ("Lukket").
    "status_lukket": {"træning": "Nej til træning", "søgning": "Nej til søgning"},
    "bots_farver": ("Rød betyder, at en kundes assistent ikke må hente siden, hvid betyder, at I har sagt nej "
                    "til træning eller søgning, og grøn betyder, at botten må hente siden."),
    # Ticket 10, punkt 5: over folden til webbureauet kun det, direktøren skal vide: hvilke slags assistenter der er
    # lukket ude, og hvad det betyder, i højst tre korte sætninger og uden botnavne.
    "kort": {
        "bruger": "Jeres hjemmeside lukker nogle af kundernes AI-assistenter ude, så de kan måske ikke svare ud fra siden.",
        "bruger_delvist": "Nogle af kundernes AI-assistenter må kun læse en del af jeres hjemmeside.",
        "bruger_aaben": "Kundernes egne AI-assistenter må gerne læse jeres hjemmeside.",
        "traening": "I har sagt nej til, at nogle AI-firmaer træner på jeres tekst.",
        "soegning": "I har sagt nej til, at nogle AI-firmaer viser jer i deres søgning.",
        "traening_soegning": "I har sagt nej til, at nogle AI-firmaer træner på jeres tekst eller viser jer i deres søgning.",
        "valg": "Det må I selv bestemme, og det er ikke en fejl.",
        "valg_soegning": "Det må I selv bestemme, men så kan I være sværere at finde i deres søgning.",
        "ingen": "Jeres hjemmeside lukker ingen AI-assistenter ude.",
        "alle_lukket": "Jeres hjemmeside lukker alle AI-assistenter ude, så de kan måske ikke læse den.",
        "alle_lukket_undtagen": "Jeres hjemmeside lukker de fleste AI-assistenter ude, så de kan måske ikke læse den.",
        "ukendt": "Vi kunne ikke se, om jeres hjemmeside lukker AI-assistenter ude.",
        # Ticket 11, punkt 2: forsiden afviste os, men robots.txt er åben. Så taler vi om robots.txt, ikke hjemmesiden.
        "ingen_afvist": ("Jeres robots.txt (en fil på hjemmesiden, der fortæller programmer, hvad de må hente) lukker ingen "
                         "AI-assistenter ude, men hjemmesiden afviste vores besøg og afviser måske også dem."),
        "bruger_aaben_afvist": ("Jeres robots.txt (en fil på hjemmesiden, der fortæller programmer, hvad de må hente) giver "
                                "kundernes egne AI-assistenter lov til at læse siden, men hjemmesiden afviste vores besøg "
                                "og afviser måske også dem."),
    },
    "fold_webbureau": "Til jeres webbureau",
    "fold_kilde": "Forklaring og kilde",
    "fold_kun_kilde": "Kilde",
    "kilde": "Kilde: {link}, dato: {dato}. Vi hentede kilden den {hentet}.",
    "kilde_citat": "Der står: »{citat}«",
    "js_titel": "JavaScript",
    "js_ok": "Jeres forside kan læses uden JavaScript (kode, der bygger siden op i browseren). Det er godt.",
    "js_afhaenger": "Uden JavaScript (kode, der bygger siden op i browseren) viser jeres forside næsten ingen tekst.",
    "llms_titel": "llms.txt",
    "llms_ja": "I har en llms.txt på jeres hjemmeside.",
    "llms_nej": "I har ingen llms.txt på jeres hjemmeside.",
    "cf_titel": "Cloudflare",
    "cf_ja": ("Jeres side ligger bag Cloudflare, som kan blokere AI-bots, selv om jeres robots.txt lukker dem ind. "
              "Spørg den, der laver jeres hjemmeside, om Cloudflare blokerer dem."),
    "cf_nej": ("Vi så ikke tegn på, at jeres side ligger bag Cloudflare, en tjeneste, der kan lukke AI-bots ude. Bruger I en lignende tjeneste, "
               "så spørg den, der laver jeres hjemmeside, om tjenesten blokerer AI-bots."),
    "tjek_titel": "Sådan har vi tjekket",
    "tjek_hentet": "Vi hentede jeres hjemmeside den {dato}. Vi læste den uden JavaScript (kode, der bygger siden op i browseren), sådan som mange AI-assistenter gør.",
    "tjek_eget_program": ("Vi brugte vores eget program og ikke AI-firmaernes, så en kundes "
                          "assistent kan få et andet resultat."),
    "tjek_sider": "Vi læste disse sider: {sider}.",
    "tjek_ingen_sider": "Vi kunne ikke læse nogen sider.",
    # Ticket 10, punkt 3: vi læser ikke PDF'er og billeder, men nogle AI-assistenter gør.
    "tjek_pdf_billeder": "Vi læser ikke PDF-filer og billeder.",
    "tjek_pdf": "Disse PDF-filer er derfor ikke med: {pdf}.",
    "tjek_pdf_andre": ("Nogle AI-assistenter læser PDF-filer og billeder, og andre gør ikke. Det, der kun står i en PDF, "
                       "er sværere at finde."),
    "tjek_fejl": "Nogle sider kunne vi ikke hente.",
    "tjek_model": ("{model} skrev svarene ud fra siderne alene, og vi har tjekket med et lille program, "
                   "at hvert citat står ordret på siden."),
    "tjek_aendret": "Jeres side kan have ændret sig, siden vi hentede den.",
    # Ticket 11, punkt 1: botlisten printes ikke, så slutlinjen siger, hvor kilderne står.
    "fod": ("Lavet med Agenttjek. Det, vi skriver om AI-bots, bygger for det meste på firmaernes egne sider. "
            "Kilden til hver bot står under »Til jeres webbureau«, når rapporten åbnes i en browser."),
    # Faste råd ud fra fakta.json (står først under "Det kan I gøre")
    "raad_alle_lukket": ("Åbn robots.txt (en fil på hjemmesiden, der fortæller programmer, hvad de må hente) "
                         "for de AI-assistenter, I gerne vil findes af. Lige nu lukker den alle programmer ude, "
                         "også dem, der henter siden for en kunde."),
    "raad_alle_lukket_undtagen": ("Åbn robots.txt (en fil på hjemmesiden, der fortæller programmer, hvad de må hente) "
                                  "for de AI-assistenter, I gerne vil findes af. Lige nu lukker den alle programmer ude "
                                  "undtagen {navne}."),
    "raad_bruger": ("Når en kunde beder sin AI-assistent om at læse jeres side, er det {navne}, der henter den. "
                    "{Pronomen} har ikke lov til det lige nu, så kundens assistent kan måske ikke læse siden. Det står i jeres "
                    "robots.txt (en fil på hjemmesiden, der fortæller programmer, hvad de må hente). Vil I sige nej til AI-træning, kan I nøjes med at lukke for {traening}, så kundernes assistenter stadig kan læse med. Den, der laver jeres hjemmeside, kan rette robots.txt for jer."),
    "raad_bruger_traening_ukendt": "de bots, der træner AI-modeller",
    "raad_cloudflare": ("Spørg den, der laver jeres hjemmeside, om Cloudflare blokerer AI-bots. Jeres side ligger bag Cloudflare, "
                        "en tjeneste, der kan lukke AI-assistenter ude, selv om jeres hjemmeside ellers lukker dem ind."),
    "raad_afvist": ("Spørg jeres webbureau, om hjemmesiden afviser programmer. Den afviste vores besøg, "
                    "og så afviser den måske også AI-assistenter."),
    "raad_javascript": ("Sørg for, at det vigtigste står som almindelig tekst på siderne. Uden JavaScript "
                        "(kode, der bygger siden op i browseren) viser jeres forside næsten ingen tekst, "
                        "og mange AI-assistenter kører ikke JavaScript."),
    # Står efter rådene fra svarene, fordi det kræver hjælp fra den, der laver siden.
    "raad_schema": ("Bed den, der laver jeres hjemmeside, om også at skrive åbningstiderne i de strukturerede data "
                    "(en usynlig beskrivelse af virksomheden i sidens kode). Lige nu står de der ikke."),
}

TAL = ["nul", "ét", "to", "tre", "fire", "fem", "seks", "syv", "otte", "ni", "ti"]
MAANEDER = ["januar", "februar", "marts", "april", "maj", "juni", "juli", "august",
            "september", "oktober", "november", "december"]

TANKESTREG = re.compile("[\u2012-\u2015]")
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B05-\u2B07\u2B1B\u2B1C\u2B50\u2B55"
                   "\u231A\u231B\u23E9-\u23F3\u23F8-\u23FA\uFE0F]")
PRIKKER = re.compile(r"\[\s*(?:\.{3,}|\u2026)\s*\]|\(\s*(?:\.{3,}|\u2026)\s*\)|\.{3,}|\u2026")
OVERSKRIFT = re.compile(r"^##\s+(\S+?)\s*:\s*(.+?)\s*$")
USYNLIGE = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"), None)
TEL_MAILTO = re.compile(r"\s*\((?:tel|mailto):[^)]{0,100}\)", re.I)  # hent.py skriver dem efter linkteksten
JSON_FEJL = {
    "Expecting ',' delimiter": "der mangler et komma",
    "Expecting ':' delimiter": "der mangler et kolon efter et feltnavn",
    "Expecting property name enclosed in double quotes": "forventede et feltnavn i dobbelte anførselstegn (måske et komma for meget)",
    "Expecting value": "forventede en værdi (måske et komma for meget eller et manglende anførselstegn)",
    "Unterminated string starting at": "en tekst mangler sit afsluttende anførselstegn",
    "Invalid control character at": "et linjeskift eller en tabulator står inde i en tekst",
    "Extra data": "der står mere efter den sidste afsluttende klamme",
}

BRUG = "Brug: python3 lav_rapport.py <kørselsmappe>   (mappen med sider/, fakta.json og svar.json)"


class Brugsfejl(Exception):
    """Forkert brug: exit 2."""


# ---------- Indlæsning ----------

def laes_json(sti: Path, navn: str, hjaelp: str):
    if not sti.is_file():
        raise Brugsfejl("%s findes ikke i %s. %s" % (navn, sti.parent, hjaelp))
    try:
        tekst = sti.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Brugsfejl("%s er ikke gemt som UTF-8. Gem filen som UTF-8, og kør igen." % navn)
    try:
        return json.loads(tekst)
    except json.JSONDecodeError as fejl:
        forklaring = next((v for k, v in JSON_FEJL.items() if fejl.msg.startswith(k)), fejl.msg)
        raise Brugsfejl("%s er ikke gyldig JSON: linje %d, tegn %d: %s. Ret filen, og kør igen."
                        % (navn, fejl.lineno, fejl.colno, forklaring))


def laes_spoergsmaal(sti: Path = SPOERGSMAAL_FIL) -> list:
    if not sti.is_file():
        raise Brugsfejl("Skillen mangler %s. Installér skillen igen." % sti.name)
    ud = []
    for linje in sti.read_text(encoding="utf-8-sig").splitlines():
        m = OVERSKRIFT.match(linje)
        if m:
            ud.append((m.group(1), m.group(2)))
    if not ud:
        raise Brugsfejl("%s har ingen spørgsmål. Hvert spørgsmål skal være en overskrift som \"## s1: Hvad laver I?\"." % sti.name)
    return ud


def norm(tekst: str) -> str:
    """Samler mellemrum (også hårde) og fjerner bløde bindestreger. Store og små bogstaver tæller."""
    tekst = unicodedata.normalize("NFC", tekst).translate(USYNLIGE)
    return " ".join(tekst.split())


def antal_ord(tekst: str) -> int:
    return len(norm(tekst).split())


MARKOER = re.compile(r"^\[\.\.\.\s*[\d.,]+ ord i midten er sprunget over\s*\.\.\.\]$")


def sidetekst(sti: Path) -> str:
    """Sidens tekst uden de tre linjer øverst (Adresse, Hentet, Ord). Markøren, som hent.py sætter, hvor
    tekst er sprunget over, bliver et tegn, ingen citater kan indeholde, så den hverken kan citeres
    eller binde teksten før og efter sammen."""
    linjer = sti.read_text(encoding="utf-8-sig", errors="replace").splitlines()
    if linjer and linjer[0].startswith("Adresse:"):
        tom = next((i for i, l in enumerate(linjer) if not l.strip()), 3)
        linjer = linjer[tom + 1:]
    return "\n".join("\x00" if MARKOER.match(l.strip()) else l for l in linjer)


def sidehoved(sti: Path) -> dict:
    ud = {}
    for linje in sti.read_text(encoding="utf-8-sig", errors="replace").splitlines()[:4]:
        if ":" in linje:
            k, v = linje.split(":", 1)
            ud[k.strip().lower()] = v.strip()
    return ud


def uddrag(tekst: str, n: int = 70) -> str:
    tekst = " ".join(str(tekst).split())
    return tekst if len(tekst) <= n else tekst[:n - 3].rstrip() + "..."


def citat_dele(tekst: str) -> list:
    return [d for d in (norm(x) for x in PRIKKER.split(tekst)) if d]


def _moenster(del_: str):
    m = re.escape(del_)
    if del_[:1].isalnum():
        m = r"(?<!\w)" + m
    if del_[-1:].isalnum():
        m += r"(?!\w)"
    return re.compile(m)


def i_raekkefoelge(dele: list, kilde: str) -> bool:
    pos = 0
    for d in dele:
        m = _moenster(d).search(kilde, pos)
        if not m:
            return False
        pos = m.end()
    return True


def staar_der(del_: str, kilde: str) -> bool:
    return bool(_moenster(del_).search(kilde))


# ---------- Tjek af svar.json ----------

def _ids_tekst(kendte: list) -> str:
    return "%s til %s" % (kendte[0], kendte[-1]) if len(kendte) > 1 else kendte[0]


def _tekstfejl(id_: str, felt: str, tekst: str, fejl: list) -> None:
    m = TANKESTREG.search(tekst)
    if m:
        fejl.append('%s: "%s" har en tankestreg (%s): "%s". Skriv sætningen om med punktum, komma eller kolon.'
                    % (id_, felt, m.group(0), uddrag(tekst)))
    m = EMOJI.search(tekst)
    if m:
        fejl.append('%s: "%s" har en emoji eller et billedsymbol (%s). Slet det; kunden ser teksten.'
                    % (id_, felt, m.group(0)))


def _tjek_citat(id_: str, nr: int, c, sider: dict, fejl: list):
    if not isinstance(c, dict) or not isinstance(c.get("side"), str) or not isinstance(c.get("tekst"), str):
        fejl.append('%s: citat nr. %d skal være {"side": "<filnavn i sider/>", "tekst": "<ordret tekst>"}.' % (id_, nr))
        return None
    side, tekst = c["side"].strip(), c["tekst"]
    if not side or Path(side).name != side or side not in sider:
        navne = ", ".join(sorted(sider)) or "(ingen sider er hentet)"
        fejl.append('%s: citat nr. %d peger på siden "%s", som ikke er en af de hentede sider i fakta.json. Brug et af filnavnene: %s.'
                    % (id_, nr, side, navne))
        return None
    dele = citat_dele(tekst)
    if not dele:
        fejl.append('%s: citat nr. %d på %s er tomt. Kopiér en ordret sætning fra siden.' % (id_, nr, side))
        return None
    laengde_fejl = False
    for d in dele:
        n = len(d.split())
        if n < MIN_CITAT:
            fejl.append('%s: citatet "%s" har kun %d ord. Et citat skal have mindst %d ord pr. del, så tag lidt mere af sætningen med.'
                        % (id_, uddrag(d), n, MIN_CITAT))
            laengde_fejl = True
        elif n > MAKS_CITAT:
            fejl.append('%s: en del af citatet "%s" har %d ord. Højst %d ord pr. del; forkort det, eller spring tekst over med ...'
                        % (id_, uddrag(d), n, MAKS_CITAT))
            laengde_fejl = True
    if laengde_fejl:
        return None
    kilde = sider[side]
    if i_raekkefoelge(dele, kilde):
        return {"side": side, "tekst": " ".join(str(tekst).split())}
    if all(staar_der(d, kilde) for d in dele):
        fejl.append('%s: delene i citatet "%s" står på %s, men ikke i den rækkefølge. Brug kun ... til at springe tekst over, ikke til at bytte om på dele.'
                    % (id_, uddrag(tekst), side))
        return None
    andre = [n for n, k in sorted(sider.items()) if n != side and i_raekkefoelge(dele, k)]
    hint = ""
    if andre:
        hint = ' Det står på %s; ret "side" til det.' % " og ".join(andre)
    else:
        mangler = next(d for d in dele if not staar_der(d, kilde))
        if mangler.lower() in kilde.lower():
            hint = " Ordene står der, men med andre store og små bogstaver."
        else:
            ord_ = mangler.split(" ")
            k = next((j for j in range(len(ord_) - 1, 0, -1) if " ".join(ord_[:j]) in kilde), 0)
            if k >= 2:
                hint = ' Teksten passer frem til "%s", men ikke "%s".' % (uddrag(" ".join(ord_[max(0, k - 6):k]), 50), ord_[k])
    fejl.append('%s: citatet "%s" står ikke ordret på %s.%s Kopiér teksten præcis fra siden (store og små bogstaver tæller), og brug ... mellem dele, du springer over.'
                % (id_, uddrag(tekst), side, hint))
    return None


def _tjek_svar(id_: str, s: dict, sider: dict, fejl: list) -> dict:
    status_raa = s.get("status")
    status = norm(status_raa).lower() if isinstance(status_raa, str) else None
    if status not in STATUSSER:
        fejl.append('%s: status "%s" findes ikke. Brug "grøn", "gul", "rød" eller "grå".' % (id_, status_raa))
        status = None
    tekster = {}
    for felt in ("svar", "raad"):
        v = s.get(felt)
        if v is None:
            v = ""
        if not isinstance(v, str):
            fejl.append('%s: "%s" skal være tekst i anførselstegn.' % (id_, felt))
            v = ""
        tekster[felt] = v.strip()
    citater = s.get("citater")
    if citater is None:
        citater = []
    if not isinstance(citater, list):
        fejl.append('%s: "citater" skal være en liste, fx [{"side": "01-forside.txt", "tekst": "..."}].' % id_)
        citater = []
    svar, raad = tekster["svar"], tekster["raad"]
    if status in ("grøn", "gul") and not citater:
        fejl.append('%s er %s, men har intet citat. Tilføj mindst ét ordret citat fra siderne, eller ret status til rød.' % (id_, status))
    if status == "rød" and citater:
        fejl.append('%s er rød, men har citater. Rød betyder, at svaret ikke står på siderne, så slet citaterne, eller ret status til gul eller grøn.' % id_)
    if status in ("gul", "rød") and not raad:
        fejl.append('%s er %s, men "raad" er tomt. Skriv ét kort råd til virksomheden (højst %d ord), fx hvad de kan skrive på siden.' % (id_, status, MAKS_RAAD))
    if status == "grå" and not svar:
        fejl.append('%s er grå, men "svar" er tomt. Skriv kort, hvorfor spørgsmålet ikke passer til virksomheden.' % id_)
    if status in ("grøn", "gul") and not svar:
        fejl.append('%s er %s, men "svar" er tomt. Skriv det korte svar, assistenten ville give kunden.' % (id_, status))
    n = antal_ord(svar)
    if n > MAKS_SVAR:
        fejl.append('%s: "svar" har %d ord. Højst %d ord; skriv det kortere.' % (id_, n, MAKS_SVAR))
    n = antal_ord(raad)
    if n > MAKS_RAAD:
        fejl.append('%s: "raad" har %d ord. Højst %d ord; skriv det kortere.' % (id_, n, MAKS_RAAD))
    for felt in ("svar", "raad"):
        _tekstfejl(id_, felt, tekster[felt], fejl)
    gode = []
    for nr, c in enumerate(citater, 1):
        r = _tjek_citat(id_, nr, c, sider, fejl)
        if r:
            gode.append(r)
    return {"status": status, "svar": svar, "raad": raad, "citater": gode}


def tjek(data, spoergsmaal: list, sider: dict):
    """Returnerer (fejl, svar pr. id). Fejl er en liste af danske sætninger, der hver starter med id'et."""
    fejl = []
    if not isinstance(data, dict):
        return ['svar.json: filen skal være et objekt med felterne "virksomhed", "model" og "svar".'], {}
    for felt, hvad in (("virksomhed", "virksomhedens navn, som det står på siden"), ("model", "modellens eget navn")):
        v = data.get(felt)
        if not isinstance(v, str) or not v.strip():
            fejl.append('svar.json: feltet "%s" mangler eller er tomt. Skriv %s.' % (felt, hvad))
    liste = data.get("svar")
    if not isinstance(liste, list):
        fejl.append('svar.json: feltet "svar" skal være en liste med ét svar pr. spørgsmål.')
        return fejl, {}
    kendte = [i for i, _ in spoergsmaal]
    tekst = dict(spoergsmaal)
    set_tal = {}
    rene = {}
    for nr, s in enumerate(liste, 1):
        if not isinstance(s, dict):
            fejl.append('svar.json: svar nr. %d i listen er ikke et objekt med "id", "status", "svar", "citater" og "raad".' % nr)
            continue
        id_ = s.get("id")
        if not isinstance(id_, str) or not id_.strip():
            fejl.append('svar.json: svar nr. %d i listen har intet "id". Skriv spørgsmålets id, fx "s1".' % nr)
            continue
        id_ = id_.strip()
        set_tal[id_] = set_tal.get(id_, 0) + 1
        if id_ not in tekst:
            fejl.append('%s er ikke et af spørgsmålene i spoergsmaal.md (%s). Slet svaret, eller ret id\'et.' % (id_, _ids_tekst(kendte)))
            continue
        if set_tal[id_] == 2:
            fejl.append('%s står mere end én gang i svar.json. Slet det ene, så hvert spørgsmål har præcis ét svar.' % id_)
        if set_tal[id_] > 1:
            continue
        rene[id_] = _tjek_svar(id_, s, sider, fejl)
    for id_ in kendte:
        if id_ not in set_tal:
            fejl.append('%s mangler i svar.json. Tilføj et svar på "%s".' % (id_, tekst[id_]))
    return fejl, rene


# ---------- Rapporten ----------

CSS = """
:root {
  --papir: #f6f3ec; --flade: #fffdf8; --blaek: #1f2326; --daempet: #565c62; --svag: #858a8f; --linje: #ddd5c6;
  --accent: #2c4f5a;
  --groen: #1d5a32; --groen-lys: #e1eee3; --groen-kant: #86b892;
  --gul: #634b00; --gul-lys: #f7ecc3; --gul-kant: #d4b244;
  --roed: #8a2a1d; --roed-lys: #f5ded8; --roed-kant: #d78f80;
  --graa: #484b4e; --graa-lys: #e9e8e3; --graa-kant: #b3b2aa;
  --serif: "Iowan Old Style", "Palatino Linotype", Palatino, "Book Antiqua", Georgia, serif;
  --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", system-ui, Roboto, Helvetica, Arial, sans-serif;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { margin: 0; background: var(--papir); color: var(--blaek); font-family: var(--sans); font-size: 16px; line-height: 1.55; }
.rapport { max-width: 800px; margin: 0 auto; padding: 32px 20px 48px; overflow-wrap: break-word; word-wrap: break-word; }
a { color: var(--accent); text-underline-offset: 2px; }
h1, h2, h3 { font-family: var(--serif); font-weight: 600; line-height: 1.2; color: var(--blaek); }
h1 { font-size: 2rem; margin: 0 0 .5rem; }
h2 { font-size: 1.45rem; margin: 2.4rem 0 .8rem; padding-top: 1.3rem; border-top: 1px solid var(--linje); }
h3 { font-size: 1.08rem; margin: 0; }
p { margin: 0 0 .7rem; }
ul, ol { margin: 0; }
.overtitel { font-size: .78rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: var(--accent); margin: 0 0 .6rem; }
.meta { color: var(--daempet); font-size: .95rem; margin: 0 0 1.3rem; }
.meta .skille { color: var(--svag); margin: 0 .35rem; }
.konklusion { font-family: var(--serif); font-size: 1.32rem; line-height: 1.38; margin: 0 0 .45rem; }
.konklusion-2 { font-size: 1.02rem; margin: 0 0 1rem; }
.intro, .note { color: var(--daempet); }
.raadliste { padding-left: 1.5rem; }
.raadliste li { margin: 0 0 .65rem; padding-left: .25rem; }
.raadliste .kilde { margin: .2rem 0 0; }
.spm-ref { color: var(--daempet); }
.spmliste { list-style: none; padding: 0; }
.spm { padding: 1rem 0 1.05rem; border-top: 1px solid var(--linje); }
.spm:first-child { border-top: 0; padding-top: .3rem; }
.spm-hoved { display: flex; align-items: baseline; gap: .7rem; margin: 0 0 .35rem; }
.enkel-liste { list-style: none; padding: 0; margin: .3rem 0 .9rem; }
.spm-enkel { display: flex; align-items: baseline; gap: .7rem; padding: .3rem 0; border-top: 1px solid var(--linje); }
.spm-enkel:first-child { border-top: 0; }
.maerke, .status { flex: none; display: inline-block; text-align: center; font-family: var(--sans); font-weight: 700; border: 1.5px solid; border-radius: 999px; }
.maerke { min-width: 3.5rem; font-size: .8rem; line-height: 1.55; padding: 0 .5rem; position: relative; top: -.1rem; }
.groen { color: var(--groen); background: var(--groen-lys); border-color: var(--groen-kant); }
.gul { color: var(--gul); background: var(--gul-lys); border-color: var(--gul-kant); }
.roed { color: var(--roed); background: var(--roed-lys); border-color: var(--roed-kant); }
.graa { color: var(--graa); background: var(--graa-lys); border-color: var(--graa-kant); }
.svar { margin: 0 0 .35rem; }
details.fold > summary { cursor: pointer; color: var(--accent); font-size: .92rem; }
.fold-indhold { margin: .5rem 0 .2rem; padding: .65rem .9rem .2rem; background: var(--flade); border-left: 3px solid var(--linje); border-radius: 0 4px 4px 0; font-size: .95rem; }
.citat { margin: 0 0 .55rem; }
.citat-tekst { font-family: var(--serif); font-style: italic; }
.citat-kilde { display: block; font-size: .85rem; color: var(--daempet); }
.raad { margin: 0 0 .55rem; }
.print-fold { display: none; }
.robots-linje { font-weight: 600; }
.farver { color: var(--daempet); font-size: .92rem; }
.bots-kort { margin: 0 0 .6rem; }
details.webbureau { margin: .2rem 0 0; }
details.webbureau > summary { font-weight: 600; font-size: 1rem; padding: .3rem 0; }
details.webbureau > .fold-indhold { background: none; border-left: 0; border-radius: 0; padding: .5rem 0 0; font-size: 1rem; }
.grupper { display: grid; gap: 1.4rem; margin: 1.2rem 0 0; }
.gruppe h3 { margin: 0 0 .2rem; }
.gruppe .note { font-size: .95rem; margin: 0 0 .4rem; }
.botliste { list-style: none; padding: 0; }
.bot { padding: .5rem 0; border-top: 1px solid var(--linje); }
.bot-linje { display: flex; flex-wrap: wrap; align-items: baseline; gap: .15rem .6rem; }
.bot-navn { font-weight: 600; }
.bot-ejer { color: var(--daempet); font-size: .9rem; }
.status { margin-left: auto; font-size: .76rem; line-height: 1.5; padding: 0 .5rem; }
.aaben { color: var(--groen); background: var(--groen-lys); border-color: var(--groen-kant); }
.lukket { color: var(--roed); background: var(--roed-lys); border-color: var(--roed-kant); }
.lukket-valg { color: var(--blaek); background: var(--flade); border-color: var(--svag); }
.delvist { color: var(--gul); background: var(--gul-lys); border-color: var(--gul-kant); }
.ukendt { color: var(--graa); background: var(--graa-lys); border-color: var(--graa-kant); }
.bot details.fold { margin-top: .2rem; }
.kilde, .kilde-citat { font-size: .86rem; color: var(--daempet); margin: 0 0 .45rem; }
.fakta { display: grid; gap: 1.2rem; margin: 1.8rem 0 0; }
.faktum h3 { margin: 0 0 .3rem; }
.faktum p { margin: 0 0 .45rem; }
.fod { margin-top: 2.4rem; padding-top: .9rem; border-top: 1px solid var(--linje); font-size: .85rem; color: var(--svag); }

@media (min-width: 720px) {
  .rapport { padding: 56px 48px 72px; }
  .spm .svar, .spm details.fold { margin-left: 4.2rem; }
  h1 { font-size: 2.4rem; }
}

/* Print: højst to A4-sider for en almindelig kørsel (ticket 08). Bots står kompakt, én linje pr. bot;
   forklaring og kilde kun ved lukkede bots (se print_ogsaa i lav_html). */
@page { size: A4; margin: 11mm 13mm 12mm; }
@media print {
  html, body { background: #fff; }
  body { font-size: 10pt; line-height: 1.3; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  .rapport { max-width: none; margin: 0; padding: 0; }
  a { color: inherit; text-decoration: none; }
  h1 { font-size: 17pt; margin: 0 0 1mm; }
  h2 { font-size: 12.5pt; margin: 3.2mm 0 1.2mm; padding-top: 2mm; break-after: avoid; page-break-after: avoid; }
  h3 { font-size: 10pt; break-after: avoid; page-break-after: avoid; }
  p { margin: 0 0 1mm; }
  .overtitel { font-size: 7pt; margin: 0 0 .8mm; }
  .meta { font-size: 8.8pt; margin: 0 0 1.6mm; }
  .konklusion { font-size: 12.5pt; margin: 0 0 .8mm; }
  .konklusion-2 { font-size: 10pt; margin: 0 0 1mm; }
  .intro { font-size: 9pt; }
  .raadliste { padding-left: 5mm; }
  .raadliste li { margin: 0 0 .7mm; padding-left: .5mm; }
  .raadliste .kilde { margin: .3mm 0 0; }
  details.fold { display: none; }
  .print-fold { display: block; margin: .3mm 0 0 13mm; font-size: 8.6pt; line-height: 1.25; color: #3d4246; }
  .spm { padding: .9mm 0 1mm; break-inside: avoid; page-break-inside: avoid; }
  .spm:first-child { padding-top: 0; }
  .spm-hoved { gap: 2mm; margin: 0 0 .2mm; }
  .spm-enkel { gap: 2mm; padding: .5mm 0; break-inside: avoid; page-break-inside: avoid; }
  .maerke { min-width: 11mm; font-size: 7pt; top: 0; }
  .spm .svar { margin: 0 0 0 13mm; }
  .citat, .raad { margin: 0 0 .3mm; }
  .citat-tekst { font-size: 8.4pt; }
  .citat-kilde { display: inline; font-size: 7.4pt; }
  .grupper { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0 5mm; margin: 1.5mm 0 0; }
  .gruppe { break-inside: avoid; page-break-inside: avoid; }
  .gruppe h3 { font-size: 9pt; margin: 0 0 .3mm; }
  .gruppe .note { font-size: 7.4pt; line-height: 1.25; margin: 0 0 .6mm; }
  .bot { padding: .25mm 0; }
  .bot-linje { gap: 0 1.6mm; font-size: 8pt; line-height: 1.35; }
  .bot-ejer { font-size: 7.2pt; }
  .status { font-size: 6.4pt; }
  .bot .print-fold { margin: .2mm 0 .4mm; font-size: 7.2pt; }
  .bot .print-fold p { margin: 0 0 .3mm; }
  .bot .kilde-citat { display: none; }
  .kilde, .kilde-citat { font-size: 6.8pt; margin: 0 0 .3mm; }
  .fakta { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0 5mm; margin: 2mm 0 0; }
  .faktum { break-inside: avoid; page-break-inside: avoid; }
  .faktum p { font-size: 7.6pt; line-height: 1.25; margin: 0 0 .6mm; }
  .faktum .print-fold { margin: 0; }
  #metode p { font-size: 8.4pt; }
  .fod { margin-top: 2.5mm; padding-top: 1.2mm; font-size: 7pt; }
}
"""


def e(tekst) -> str:
    return _html.escape(str(tekst), quote=True)


def link(url, tekst) -> str:
    if isinstance(url, str) and re.match(r"^https?://", url, re.I):
        return '<a href="%s">%s</a>' % (e(url), e(tekst))
    return e(tekst)


def vaert(url) -> str:
    try:
        return urlsplit(url).hostname or str(url)
    except ValueError:
        return str(url)


def dansk_dato(tekst=None) -> str:
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", str(tekst or ""))
    if m:
        try:
            d = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return str(tekst)
    else:
        d = date.today()
    return "%d. %s %d" % (d.day, MAANEDER[d.month - 1], d.year)


def tal_ord(n: int) -> str:
    return TAL[n] if 0 <= n < len(TAL) else str(n)


def og_liste(dele: list) -> str:
    dele = [d for d in dele if d]
    if len(dele) <= 1:
        return "".join(dele)
    return ", ".join(dele[:-1]) + " og " + dele[-1]


def sidenavn(fil: str) -> str:
    stamme = re.sub(r"^\d+[-_ ]*", "", Path(fil).stem).replace("-", " ").replace("_", " ").strip()
    return (stamme[:1].upper() + stamme[1:]) if stamme else fil


def kilde_html(post: dict, med_citat: bool = True) -> str:
    url = post.get("kilde", "")
    ud = '<p class="kilde">%s</p>' % TEKSTER["kilde"].format(
        link=link(url, vaert(url)), dato=e(post.get("dato", "ikke angivet")), hentet=e(dansk_dato(post.get("hentet"))))
    if med_citat and post.get("citat"):
        # Kopierne er markdown: `kode`-tegn er formatering, ikke tekst på leverandørens side.
        ud += '<p class="kilde-citat">%s</p>' % e(TEKSTER["kilde_citat"].format(citat=post["citat"].replace("`", "")))
    return ud


def fold(etiket: str, indhold: str, print_ogsaa: bool = True, aaben: bool = False, klasse: str = "") -> str:
    ud = '<details class="fold%s"%s><summary>%s</summary><div class="fold-indhold">%s</div></details>' % (
        " " + klasse if klasse else "", " open" if aaben else "", e(etiket), indhold)
    if print_ogsaa:
        ud += '<div class="print-fold">%s</div>' % indhold
    return ud


def spm_html(id_: str, tekst: str, s: dict, sideinfo: dict) -> str:
    status = s["status"]
    svar = s["svar"] or (TEKSTER["roed_standard"] if status == "rød" else "")
    dele = []
    for c in s["citater"]:
        adr = sideinfo.get(c["side"], {}).get("adresse")
        vist = " ".join(TEL_MAILTO.sub("", c["tekst"]).split())  # kun i visningen; tjekket brugte hele teksten
        dele.append('<p class="citat"><span class="citat-tekst">»%s«</span> <span class="citat-kilde">%s %s</span></p>'
                    % (e(vist), e(TEKSTER["fra_siden"]), link(adr, sidenavn(c["side"]))))
    if s["raad"]:
        dele.append('<p class="raad"><strong>%s</strong> %s</p>' % (e(TEKSTER["raad"]), e(s["raad"])))
    folden = ""
    if dele:
        if s["citater"]:
            etiket = TEKSTER["fold_citat"] if len(s["citater"]) == 1 else TEKSTER["fold_citater"]
            if s["raad"]:
                etiket += TEKSTER["fold_og_raad"]
        else:
            etiket = TEKSTER["fold_raad"]
        folden = fold(etiket, "".join(dele))
    return ('<li class="spm" id="spm-%s" data-id="%s"><div class="spm-hoved"><span class="maerke %s">%s</span>'
            '<h3>%s</h3></div><p class="svar">%s</p>%s</li>'
            % (e(id_), e(id_), KLASSE[status], TEKSTER["maerke"][status], e(tekst), e(svar), folden))


def bot_info(fakta: dict, bots: list) -> list:
    efter_navn = {b["navn"].lower(): b for b in bots}
    robots = fakta.get("robots") or {}
    liste = robots.get("bots") or []
    if not liste:
        status = "åben" if robots.get("findes") is False else "ukendt"
        liste = [{"navn": b["navn"], "ejer": b.get("ejer", ""), "slags": b.get("slags", ""), "status": status} for b in bots]
    ud = []
    for b in liste:
        if not isinstance(b, dict) or not b.get("navn"):
            continue
        info = dict(efter_navn.get(str(b["navn"]).lower(), {}))
        info.update({k: v for k, v in b.items() if v not in (None, "")})
        info["slags"] = unicodedata.normalize("NFC", str(info.get("slags", ""))).lower()
        info["status"] = unicodedata.normalize("NFC", str(info.get("status", "ukendt"))).lower()
        if info["status"] not in TEKSTER["status"]:
            info["status"] = "ukendt"
        ud.append(info)
    return ud


def undtagne(bots: list) -> list:
    """Navnene på de bots, der har deres egen regel, som åbner, når * lukker alt."""
    return [b["navn"] for b in bots if b["status"] in ("åben", "delvist")]


def faste_raad(fakta: dict, bots: list, alle_bots: list):
    """Faste råd ud fra fakta.json som (først, sidst). Først i "Det kan I gøre": alle lukket eller lukkede
    bruger-bots og afvist. Sidst, efter rådene fra svarene: Cloudflare og JavaScript."""
    foerst, sidst = [], []
    robots = fakta.get("robots") or {}
    if robots.get("alle_lukket"):
        undtagen = undtagne(bots)
        foerst.append(e(TEKSTER["raad_alle_lukket_undtagen"].format(navne=og_liste(undtagen)) if undtagen
                        else TEKSTER["raad_alle_lukket"]))
    else:
        lukkede = [b for b in bots if b["slags"] == "bruger" and b["status"] == "lukket"]
        if lukkede:
            ejere = {str(b.get("ejer", "")).lower() for b in lukkede}
            traening = [b["navn"] for b in alle_bots if b.get("slags") == "træning" and str(b.get("ejer", "")).lower() in ejere]
            foerst.append(e(TEKSTER["raad_bruger"].format(
                navne=og_liste([b["navn"] for b in lukkede]),
                Pronomen="Den" if len(lukkede) == 1 else "De",
                traening=og_liste(traening) or TEKSTER["raad_bruger_traening_ukendt"]))
                # Ticket 11, punkt 1: kilden står lige under rådet, også på papir, for botlisten printes ikke.
                + "".join(kilde_html(b, med_citat=False) for b in lukkede if b.get("kilde")))
    if fakta.get("afvist"):
        foerst.append(e(TEKSTER["raad_afvist"]))
    if fakta.get("cloudflare"):
        sidst.append(e(TEKSTER["raad_cloudflare"]))
    if (fakta.get("javascript") or {}).get("afhaenger"):
        sidst.append(e(TEKSTER["raad_javascript"]))
    return foerst, sidst


def kort_om_bots(robots: dict, bots: list, afvist: bool = False) -> str:
    """Teksten over folden til webbureauet (ticket 10, punkt 5): hvilke slags assistenter der er lukket ude, og
    hvad det betyder, i højst tre korte sætninger og uden botnavne. Afviste hjemmesiden vores besøg (afvist i
    fakta.json), siger teksten ikke, at den lukker AI-assistenter ind, men at robots.txt gør (ticket 11, punkt 2)."""
    k = TEKSTER["kort"]
    if robots.get("alle_lukket"):
        return k["alle_lukket_undtagen" if undtagne(bots) else "alle_lukket"]
    if robots.get("findes") is None or (bots and all(b["status"] == "ukendt" for b in bots)):
        return k["ukendt"]
    lukket = {b["slags"] for b in bots if b["status"] == "lukket"}
    delvist = {b["slags"] for b in bots if b["status"] == "delvist"}
    if not lukket and not delvist:
        return k["ingen_afvist" if afvist else "ingen"]
    ud = [k["bruger"] if "bruger" in lukket else k["bruger_delvist"] if "bruger" in delvist
          else k["bruger_aaben_afvist" if afvist else "bruger_aaben"]]
    if "træning" in lukket and "søgning" in lukket:
        ud += [k["traening_soegning"], k["valg_soegning"]]
    elif "søgning" in lukket:
        ud += [k["soegning"], k["valg_soegning"]]
    elif "træning" in lukket:
        ud += [k["traening"], k["valg"]]
    return " ".join(ud)


def navn_er_adressen(navn: str, adresse: str) -> bool:
    """Står virksomhedens navn som adressen (fx 127.0.0.1), står den kun én gang i toppen (ticket 11, punkt 3)."""
    def kort(t) -> str:
        return re.sub(r"^(?:https?://)?(?:www\.)?", "", norm(str(t or "")).lower()).rstrip("/")
    return bool(kort(navn)) and kort(navn) in (kort(vaert(adresse)), kort(adresse))


def lav_html(data: dict, svar: dict, spoergsmaal: list, fakta: dict, botsdata: dict, sideinfo: dict) -> str:
    alle_bots = botsdata.get("bots", [])
    fakta_poster = {f.get("id"): f for f in botsdata.get("fakta", [])}
    virksomhed = data["virksomhed"].strip()
    adresse = fakta.get("endelig_adresse") or fakta.get("adresse") or ""
    dato = dansk_dato(fakta.get("hentet"))
    i_alt = len(spoergsmaal)
    taelling = {st: sum(1 for s in svar.values() if s["status"] == st) for st in STATUSSER}

    top = ['<header class="top">',
           '<p class="overtitel">%s</p>' % e(TEKSTER["overtitel"]),
           '<h1>%s</h1>' % e(TEKSTER["titel"]),
           '<p class="meta">%s</p>' % '<span class="skille">·</span>'.join(
               "<span>%s</span>" % d for d in ([] if navn_er_adressen(virksomhed, adresse) else [e(virksomhed)])
               + [link(adresse, vaert(adresse)), e(dato)])]
    # Ingen sider kunne læses (exit 3, afvist eller alle lukket): sig det og hvorfor i stedet for "0 af 10".
    ulaest = not fakta.get("sider") and not sideinfo
    bots = bot_info(fakta, alle_bots)
    if ulaest:
        if (fakta.get("robots") or {}).get("alle_lukket"):
            undtagen = undtagne(bots)
            grund = (TEKSTER["ulaest_alle_lukket_undtagen"].format(navne=og_liste(undtagen)) if undtagen
                     else TEKSTER["ulaest_alle_lukket"])
        elif fakta.get("afvist"):
            grund = TEKSTER["ulaest_afvist"]
        else:
            fundet = [f for f in fakta.get("fejl") or [] if isinstance(f, str) and f.startswith("Forsiden kunne ikke hentes: ")]
            grund = (TEKSTER["ulaest_fejl"].format(grund=fundet[0].split(": ", 1)[1].strip().rstrip("."))
                     if fundet else TEKSTER["ulaest_fejl_ukendt"])
        top += ['<p class="konklusion">%s</p>' % e(TEKSTER["konklusion_ulaest"]),
                '<p class="konklusion-2">%s</p>' % e(grund)]
        for s in svar.values():
            if s["status"] == "rød" and not s["svar"]:
                s["svar"] = TEKSTER["roed_ulaest"]
    else:
        top.append('<p class="konklusion">%s</p>' % e(TEKSTER["konklusion"].format(groenne=taelling["grøn"], i_alt=i_alt)))
        if taelling["gul"] or taelling["rød"]:
            top.append('<p class="konklusion-2 graense">%s</p>' % e(TEKSTER["graense"]))
    andre = []
    if taelling["gul"]:
        andre.append(TEKSTER["gule"].format(antal=tal_ord(taelling["gul"])))
    if taelling["rød"]:
        andre.append(TEKSTER["roede"].format(antal=tal_ord(taelling["rød"])))
    if taelling["grå"]:
        a = tal_ord(taelling["grå"])
        andre.append(TEKSTER["graa"].format(Antal=a[:1].upper() + a[1:]))
    if andre and not ulaest:
        top.append('<p class="konklusion-2">%s</p>' % e(" ".join(andre)))
    top.append('<p class="intro">%s</p>' % e(TEKSTER["intro_ulaest" if ulaest else "intro"]))
    if not ulaest:  # lige under forklaringen af tjekket, uden modelnavnet (ticket 10, punkt 1)
        top.append('<p class="intro">%s</p>' % e(TEKSTER["intro_eget_program"]))
    top.append("</header>")

    foerst, sidst = faste_raad(fakta, bots, alle_bots)
    # Intet læst, og alle svar har samme råd (ticket 09, punkt 3): rådet står én gang under spørgsmålene i stedet
    # for ved hvert spørgsmål. Lukker robots.txt alt, eller afviste siden os, siger et fast råd allerede det samme
    # i "Det kan I gøre", så svarenes råd står ikke også dér.
    raadene = [svar[i]["raad"] for i, _ in spoergsmaal if svar[i]["raad"]]
    faelles = raadene[0] if ulaest and len({norm(r).rstrip(".").lower() for r in raadene}) == 1 else ""
    forklaret = bool(faelles) and bool((fakta.get("robots") or {}).get("alle_lukket") or fakta.get("afvist"))
    grupper = []  # [noegle, råd, [spørgsmål], rød]: samme råd ved flere spørgsmål bliver ét punkt
    for id_, tekst in spoergsmaal:
        s = svar[id_]
        if s["status"] in ("gul", "rød") and s["raad"] and not forklaret:
            noegle = norm(s["raad"]).rstrip(".").lower()
            gruppe = next((g for g in grupper if g[0] == noegle), None)
            if gruppe:
                gruppe[2].append(tekst)
                gruppe[3] = gruppe[3] or s["status"] == "rød"
            else:
                grupper.append([noegle, s["raad"], [tekst], s["status"] == "rød"])
    punkter = list(foerst)
    # Rådene fra røde svar før dem fra gule (ellers spørgsmålenes rækkefølge), så de faste råd, der kræver hjælp.
    for _, raad, spm_tekster, _ in sorted(grupper, key=lambda g: not g[3]):
        ref = TEKSTER["alle_spm"] if 1 < len(spm_tekster) == i_alt else " ".join(spm_tekster)
        punkter.append('%s <span class="spm-ref">(%s)</span>' % (e(raad), e(ref)))
    punkter += sidst
    # Åbningstider i strukturerede data (fakta fra hent.py): kun når et spørgsmål om åbningstider ikke er gråt.
    tider = [svar[i]["status"] for i, t in spoergsmaal if re.search(r"åbent|åbningstid", t, re.I)]
    if fakta.get("schema_aabningstider") is False and fakta.get("sider") and tider and "grå" not in tider:
        punkter.append(e(TEKSTER["raad_schema"]))
    punkter = punkter[:MAKS_PUNKTER]
    goer = ['<section id="det-kan-i-goere"><h2>%s</h2>' % e(TEKSTER["goer_titel"])]
    if punkter:
        goer.append('<ol class="raadliste">%s</ol>' % "".join("<li>%s</li>" % p for p in punkter))
    else:
        ukendt = (fakta.get("robots") or {}).get("findes") is None
        goer.append("<p>%s</p>" % e(TEKSTER["goer_tom_ukendt" if ukendt else "goer_tom"]))
    goer.append("</section>")

    spm = ['<section id="spoergsmaal"><h2>%s</h2>' % e(TEKSTER["spm_titel"])]
    if ulaest:  # ticket 11, punkt 3: ingen kort med ens svar, men én forklaring og spørgsmålene som en enkel liste
        spm += ['<p class="intro">%s</p>' % e(TEKSTER["spm_ulaest"]),
                '<ul class="enkel-liste">%s</ul>' % "".join(
                    '<li class="spm-enkel" data-id="%s"><span class="maerke %s">%s</span><span>%s</span></li>'
                    % (e(i), KLASSE[svar[i]["status"]], TEKSTER["maerke"][svar[i]["status"]], e(t)) for i, t in spoergsmaal)]
    else:
        spm += ['<p class="intro">%s</p>' % e(TEKSTER["spm_intro"]),
                '<ol class="spmliste">%s</ol>' % "".join(spm_html(i, t, svar[i], sideinfo) for i, t in spoergsmaal)]
    if faelles:
        spm.append('<p class="raad"><strong>%s</strong> %s</p>' % (e(TEKSTER["raad"]), e(faelles)))
    spm.append("</section>")

    robots = fakta.get("robots") or {}
    # Ticket 10, punkt 5: teknikken (robots.txt-linjen, hele botlisten, JavaScript, llms.txt og Cloudflare) står i
    # folden "Til jeres webbureau", lukket på skærmen og ikke i print. Over folden står kun kort_om_bots().
    afs = ["<p>%s</p>" % e(TEKSTER["bots_intro"])]
    lukkede = [b["navn"] for b in bots if b["status"] == "lukket"]
    delvise = [b["navn"] for b in bots if b["status"] == "delvist"]
    if robots.get("alle_lukket"):
        # Har nogle bots deres egen regel, der åbner, må vi ikke sige "også alle AI-bots".
        undtagen = [b["navn"] for b in bots if b["status"] in ("åben", "delvist")]
        linje = (TEKSTER["bots_alle_lukket_undtagen"].format(navne=og_liste(undtagen)) if undtagen
                 else TEKSTER["bots_alle_lukket"])
    elif robots.get("findes") is None:  # robots.txt svarede 5xx eller 429, eller vi kunne ikke nå den
        linje = TEKSTER["bots_ukendt"]
    elif robots.get("findes") is False:
        linje = TEKSTER["bots_ingen_robots"]
    elif lukkede:
        linje = TEKSTER["bots_lukket"].format(navne=og_liste(lukkede))
    else:
        linje = TEKSTER["bots_alle_aabne"]
    if delvise:
        linje += " " + TEKSTER["bots_delvist"].format(navne=og_liste(delvise))
    afs.append('<p class="robots-linje">%s</p><p class="farver">%s</p><div class="grupper">'
               % (e(linje), e(TEKSTER["bots_farver"])))
    raekke = {"lukket": 0, "delvist": 1, "ukendt": 2, "åben": 3}
    kendte_slags = list(TEKSTER["slags"])
    for slags in kendte_slags + sorted({b["slags"] for b in bots} - set(kendte_slags)):
        gruppe = sorted([b for b in bots if b["slags"] == slags], key=lambda b: raekke.get(b["status"], 9))
        if not gruppe:
            continue
        titel, note = TEKSTER["slags"].get(slags, (slags[:1].upper() + slags[1:], ""))
        afs.append('<div class="gruppe"><h3>%s</h3>%s<ul class="botliste">' % (e(titel), '<p class="note">%s</p>' % e(note) if note else ""))
        for b in gruppe:
            indhold = ""
            if b.get("forklaring"):
                indhold += "<p>%s</p>" % e(b["forklaring"])
            if b.get("kilde"):
                indhold += kilde_html(b)
            klasse = {"åben": "aaben", "lukket": "lukket", "delvist": "delvist"}.get(b["status"], "ukendt")
            status_tekst = TEKSTER["status"][b["status"]]
            if klasse == "lukket" and b["slags"] != "bruger":
                klasse = "lukket-valg"  # at lukke for træning eller søgning er et valg, ikke en fejl: ikke rødt
                status_tekst = TEKSTER["status_lukket"].get(b["slags"], status_tekst)
            afs.append('<li class="bot"><div class="bot-linje"><span class="bot-navn">%s</span><span class="bot-ejer">%s</span>'
                       '<span class="status %s">%s</span></div>%s</li>'
                       % (e(b["navn"]), e(b.get("ejer", "")), klasse,
                          e(status_tekst),
                          # Hele listen står i folden til webbureauet, som ikke kommer med i print.
                          fold(TEKSTER["fold_kilde"], indhold, False,
                               aaben=b["status"] != "åben") if indhold else ""))
        afs.append("</ul></div>")
    afs.append('</div><div class="fakta">')
    js = fakta.get("javascript") or {}
    for titel, tekst, post_id in (
            (TEKSTER["js_titel"], TEKSTER["ikke_tjekket"] if ulaest else
             TEKSTER["js_afhaenger"] if js.get("afhaenger") else TEKSTER["js_ok"], "javascript"),
            (TEKSTER["llms_titel"], TEKSTER["ikke_tjekket"] if ulaest else
             TEKSTER["llms_ja"] if fakta.get("llms_txt") else TEKSTER["llms_nej"], "llms-txt"),
            (TEKSTER["cf_titel"], TEKSTER["cf_ja"] if fakta.get("cloudflare") else TEKSTER["cf_nej"], "cloudflare")):
        post = fakta_poster.get(post_id, {})
        afs.append('<div class="faktum"><h3>%s</h3><p>%s</p>' % (e(titel), e(tekst)))
        if post.get("tekst"):
            afs.append("<p>%s</p>" % e(post["tekst"]))
        if post.get("kilde"):
            afs.append(fold(TEKSTER["fold_kun_kilde"], kilde_html(post, med_citat=False), False))
        afs.append("</div>")
    afs.append("</div>")
    bots_afsnit = ('<section id="bots"><h2>%s</h2><p class="bots-kort">%s</p>%s</section>'
                   % (e(TEKSTER["bots_titel"]), e(kort_om_bots(robots, bots, bool(fakta.get("afvist")))),
                      fold(TEKSTER["fold_webbureau"], "\n".join(afs), False, klasse="webbureau")))

    metode = ['<section id="metode"><h2>%s</h2>' % e(TEKSTER["tjek_titel"])]
    if ulaest:  # ticket 11, punkt 3: intet hentet, så intet om programmet, PDF'er eller citater
        metode.append("<p>%s %s</p>" % (e(TEKSTER["tjek_proevede"].format(dato=dato)), e(TEKSTER["tjek_ingen_sider"])))
    else:
        sider = [link(i.get("adresse"), sidenavn(f)) for f, i in sideinfo.items()]
        metode.append("<p>%s %s</p>" % (e(TEKSTER["tjek_hentet"].format(dato=dato)), e(TEKSTER["tjek_eget_program"])))
        metode.append("<p>%s</p>" % (TEKSTER["tjek_sider"].format(sider=og_liste(sider)) if sider else e(TEKSTER["tjek_ingen_sider"])))
        pdf = [link(p.get("adresse"), p.get("tekst") or vaert(p.get("adresse", ""))) for p in fakta.get("pdf") or [] if isinstance(p, dict)]
        pdf_tekst = [e(TEKSTER["tjek_pdf_billeder"])]
        if pdf:
            pdf_tekst.append(TEKSTER["tjek_pdf"].format(pdf=og_liste(pdf)))
        pdf_tekst.append(e(TEKSTER["tjek_pdf_andre"]))
        metode.append("<p>%s</p>" % " ".join(pdf_tekst))
        if fakta.get("fejl"):
            metode.append("<p>%s</p>" % e(TEKSTER["tjek_fejl"]))
        metode.append("<p>%s %s</p>" % (e(TEKSTER["tjek_model"].format(model=data["model"].strip())), e(TEKSTER["tjek_aendret"])))
    metode.append("</section>")

    return ('<!doctype html>\n<html lang="da">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s: %s</title>\n<style>%s</style>\n</head>\n<body>\n<main class="rapport">\n%s\n%s\n%s\n%s\n%s\n'
            '<footer class="fod">%s</footer>\n</main>\n</body>\n</html>\n'
            % (e(TEKSTER["titel"]), e(virksomhed), CSS, "\n".join(top), "\n".join(goer), "\n".join(spm),
               bots_afsnit, "\n".join(metode), e(TEKSTER["fod"])))


# ---------- Hovedprogram ----------

def laes_koersel(mappe: Path) -> tuple:
    """(spoergsmaal, fakta, data, sider, sideinfo) for kørselsmappen, eller Brugsfejl. vaerktoej/tjek_facit.py
    bruger den også, så facit-tjekket kontrollerer citaterne præcis som her (ticket 11, punkt 4)."""
    spoergsmaal = laes_spoergsmaal()
    fakta = laes_json(mappe / "fakta.json", "fakta.json", "Kør hent.py først, så mappen har sider/ og fakta.json.")
    data = laes_json(mappe / "svar.json", "svar.json", "Skriv svarene i svar.json (se SKILL.md), og kør igen.")
    if not isinstance(fakta, dict):
        raise Brugsfejl("fakta.json skal være et objekt. Kør hent.py igen.")

    sider_mappe = mappe / "sider"
    sider = {}
    sideinfo = {}
    # Kun de sider, hent.py har hentet (fakta.json), tæller; andre filer i sider/ kan ikke citeres.
    hentede = {s.get("fil") for s in fakta.get("sider") or [] if isinstance(s, dict) and isinstance(s.get("fil"), str)}
    if sider_mappe.is_dir():
        for sti in sorted(sider_mappe.iterdir()):
            if sti.is_file() and sti.suffix.lower() == ".txt" and sti.name in hentede:
                sider[sti.name] = norm(sidetekst(sti))
                sideinfo[sti.name] = {"adresse": sidehoved(sti).get("adresse")}
    for s in fakta.get("sider") or []:
        if isinstance(s, dict) and s.get("fil") in sideinfo and s.get("adresse"):
            sideinfo[s["fil"]]["adresse"] = s["adresse"]
    return spoergsmaal, fakta, data, sider, sideinfo


def koer(argumenter: list) -> int:
    if any(a in ("-h", "--help") for a in argumenter):
        print((__doc__ or "").strip())
        return 0
    if len(argumenter) != 1:
        raise Brugsfejl("Forkert brug. %s" % BRUG)
    mappe = Path(argumenter[0]).expanduser()
    if not mappe.is_dir():
        raise Brugsfejl("Mappen findes ikke: %s. %s" % (mappe, BRUG))
    botsdata = laes_json(BOTS_FIL, "bots.json", "Installér skillen igen.")
    spoergsmaal, fakta, data, sider, sideinfo = laes_koersel(mappe)

    fejl, svar = tjek(data, spoergsmaal, sider)
    if fejl:
        print("svar.json skal rettes, før vi kan lave rapporten (%d fejl):" % len(fejl))
        for nr, f in enumerate(fejl, 1):
            print("%d. %s" % (nr, f))
        print("Ret svar.json, og kør lav_rapport.py igen. Intet er skrevet.")
        return 1

    html = lav_html(data, svar, spoergsmaal, fakta, botsdata, sideinfo)
    ud = mappe / "rapport.html"
    ud.write_text(html, encoding="utf-8")
    t = {st: sum(1 for s in svar.values() if s["status"] == st) for st in STATUSSER}
    print("Rapporten er skrevet: %s" % ud)
    print("Grøn %d, gul %d, rød %d, grå %d." % (t["grøn"], t["gul"], t["rød"], t["grå"]))
    print("Åbn den i en browser, og print som PDF (A4), hvis kunden skal have den på papir.")
    return 0


def main() -> int:
    try:
        return koer(sys.argv[1:])
    except Brugsfejl as fejl:
        print(str(fejl))
        return 2


if __name__ == "__main__":
    sys.exit(main())
