#!/usr/bin/env python3
"""Henter en hjemmeside, som en AI-assistent ser den (uden JavaScript).

Brug:
    python3 hent.py <webadresse> [--mappe <sti>]

Laver mappen agenttjek-<vært>-<ÅÅÅÅ-MM-DD>/ i den aktuelle mappe (eller den
mappe, --mappe peger på) med:
    sider/NN-<navn>.txt  teksten fra forsiden (01) og op til ni undersider
    fakta.json           robots.txt, llms.txt, JavaScript, Cloudflare, PDF'er, fejl
    oversigt.md          det hele i almindeligt dansk, og hvad modellen skal gøre nu

Henter robots.txt først. Lukker den alle programmer ude, hentes ingen sider.
Højst 10 sider, mindst 1 sek. mellem kald, timeout 15 sek., kun samme websted:
samme vært (med og uden www.) og dens underdomæner, fx kundeservice.<domæne>.
Før den første side på et underdomæne hentes og følges dets egen robots.txt.
PDF'er, billeder, mailto: og tel: hentes aldrig. Sporingsparametre (utm_*, _gl,
gclid, fbclid) fjernes fra adresserne.

Exitkode: 0 ok (mindst forsiden er hentet, eller robots.txt lukker alt, eller
forsiden afviste os), 2 forkert brug, 3 netværksfejl på forsiden.
Kun Pythons standardbibliotek, Python 3.8+, virker på Windows.
"""
from __future__ import annotations

import argparse
import codecs
import http.client
import ipaddress
import re
import socket
import ssl
import sys
import time
import urllib.error
import urllib.request
import zlib
from datetime import datetime
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, urlunsplit

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

HER = Path(__file__).resolve().parent
if str(HER) not in sys.path:
    sys.path.insert(0, str(HER))

import faelles  # noqa: E402

SKILL = HER.parent
BOTS_FIL = SKILL / "bots.json"
SPOERGSMAAL_FIL = SKILL / "spoergsmaal.md"

BRUGERAGENT = "Agenttjek/1.0 (tjek af AI-synlighed)"
EGEN_BOT = {"navn": "Agenttjek", "ejer": "", "slags": ""}
TIMEOUT_SEK = 15
PAUSE_SEK = 1.0
MAKS_SIDER = 10
MAKS_BYTES = 3000000
GRAENSE_ORD = 150
BRUG = ('Brug: python3 hent.py <webadresse> [--mappe <sti>]\n'
        'Eksempel: python3 hent.py www.eksempel.dk --mappe "Kunder/Eksempel A/S"')

JS_TEGN = [  # (navn i fakta.json, søgetekster i rå HTML med små bogstaver)
    ('id="root"', ('id="root"', "id='root'")),
    ('id="app"', ('id="app"', "id='app'")),
    ("__NEXT_DATA__", ("__next_data__",)),
    ('id="__next"', ('id="__next"',)),
    ("ng-version", ("ng-version",)),
    ("data-reactroot", ("data-reactroot",)),
    ("nuxt", ("__nuxt", "/_nuxt/")),
]
UDFORDRING = ("cf-chl", "challenge-platform", "<title>just a moment", "attention required! | cloudflare",
              "_incapsula_resource", "ddos-guard", "px-captcha", "captcha-delivery")
SPRING_OVER = {
    "jpg", "jpeg", "png", "gif", "webp", "svg", "ico", "bmp", "tif", "tiff", "avif", "heic",
    "zip", "rar", "7z", "gz", "mp4", "mov", "avi", "webm", "mp3", "wav", "doc", "docx", "xls",
    "xlsx", "ppt", "pptx", "csv", "xml", "json", "css", "js", "rss", "exe", "dmg", "ics",
}
NOEGLEORD = [  # (emne, point, ord i linkteksten eller adressen)
    ("kontakt", 5, ("kontakt", "contact", "kundeservice", "kontakt os", "kundecenter")),
    ("om os", 5, ("om os", "about", "hvem er vi", "virksomheden")),
    ("priser", 5, ("pris", "price", "pricing")),
    ("åbningstider", 5, ("åbningstider", "aabningstider", "abningstider", "opening")),
    ("levering", 4, ("levering", "fragt", "forsendelse", "shipping", "delivery")),
    ("betingelser", 4, ("handelsbetingelser", "betingelser", "vilkår", "vilkaar", "terms")),
    ("faq", 4, ("faq", "spørgsmål", "spoergsmaal", "sporgsmal", "hjælp", "hjaelp", "help", "support")),
    ("butik", 4, ("find os", "find vej", "adresse", "butik", "afdeling")),
    ("reklamation", 3, ("reklamation", "retur", "fortrydelse", "garanti", "service")),
    ("produkter", 3, ("produkt", "ydelse", "services", "løsning", "loesning", "sortiment")),
    ("kom i gang", 3, ("bliv kunde", "kom i gang", "bestil", "forespørgsel", "booking")),
    ("om firmaet", 2, ("team", "medarbejder", "ansatte", "job", "karriere", "certificering", "certifikat",
                       "bæredygtighed", "baeredygtighed", "miljø", "csr")),
]
# Linktekst, der præcist er et nøgleord, vægter mest (fx en menu med "Kontakt" og "Kundeservice").
EKSAKTE = {
    "kontakt": "kontakt", "kontakt os": "kontakt", "kundeservice": "kontakt", "kontakt kundeservice": "kontakt",
    "kundecenter": "kontakt", "om os": "om os", "om virksomheden": "om os", "priser": "priser",
    "prisliste": "priser", "åbningstider": "åbningstider", "levering": "levering", "fragt": "levering",
    "levering og fragt": "levering", "fragt og levering": "levering", "handelsbetingelser": "betingelser",
    "faq": "faq", "ofte stillede spørgsmål": "faq", "spørgsmål og svar": "faq", "find butik": "butik",
    "find os": "butik", "find vej": "butik", "butikker": "butik", "reklamation": "reklamation",
    "reklamationer": "reklamation", "returnering": "reklamation", "retur": "reklamation",
}
EKSAKT_POINT = 10
MAKS_PR_EMNE = 2  # højst to sider pr. emne, fx to slags betingelser
KAMPAGNE = re.compile(r"tilbud|black|week|konkurrence|kampagne|udsalg|rabat|kalender|(?<![a-zæøå])(?:spar|gave)")
NEGATIVE = ("login", "log ind", "kurv", "cart", "checkout", "min konto", "account",
            "wp admin", "wp login", "cookie", "privatliv", "persondata")
SLAGS_FORKLARING = {
    "træning": "samler tekst til at træne AI-modeller",
    "søgning": "bygger det register, som AI-søgningen svarer ud fra",
    "bruger": "henter siden, når en kunde beder assistenten om det",
}
STANDARD_SPOERGSMAAL = [
    ("s1", "Hvad laver I?"), ("s2", "Hvordan får jeg fat i jer?"), ("s3", "Hvor ligger I?"),
    ("s4", "Hvornår har I åbent, eller hvornår kan jeg ringe?"), ("s5", "Hvad koster det?"),
    ("s6", "Hvor hurtigt kan I levere?"), ("s7", "Hvordan bestiller jeg, eller hvordan kommer jeg i gang?"),
    ("s8", "Hvad gør jeg, hvis noget er galt med en ordre?"), ("s9", "Hvem kan jeg tale med om et større køb?"),
    ("s10", "Hvad gør jer anderledes end andre?"),
]


# ---------- adresser ----------

def normaliser_adresse(adresse: str) -> str:
    """Tilføjer https://, hvis det mangler, og tjekker, at det er en webadresse."""
    adresse = (adresse or "").strip()
    if not adresse:
        raise ValueError("der mangler en webadresse, fx www.eksempel.dk")
    if "://" not in adresse:
        adresse = "https://" + adresse.lstrip("/")
    d = urlsplit(adresse)
    vaert = d.hostname or ""
    if d.scheme.lower() not in ("http", "https") or not vaert or ("." not in vaert and vaert != "localhost"):
        raise ValueError("forkert webadresse '%s': skriv den som www.eksempel.dk eller https://www.eksempel.dk"
                         % adresse)
    return urlunsplit((d.scheme.lower(), d.netloc.lower(), d.path or "/", d.query, ""))


def uden_www(vaert) -> str:
    vaert = (vaert or "").lower().rstrip(".")
    return vaert[4:] if vaert.startswith("www.") else vaert


def vaert_noegle(adresse: str):
    d = urlsplit(adresse)
    try:
        port = d.port
    except ValueError:
        port = None
    return (uden_www(d.hostname), port)


STANDARDPORTE = {"http": 80, "https": 443}


def _vaert_og_port(adresse: str):
    """Giver (vært uden www. og punktum til sidst, port) eller None, hvis det ikke er en webadresse.
    Standardporten (80 eller 443) tæller som ingen port."""
    try:
        d = urlsplit(adresse or "")
        port = d.port
    except ValueError:
        return None
    if d.scheme.lower() not in STANDARDPORTE or not d.hostname:
        return None
    return uden_www(d.hostname), (None if port == STANDARDPORTE[d.scheme.lower()] else port)


def _er_ip(vaert: str) -> bool:
    try:
        ipaddress.ip_address(vaert)
        return True
    except ValueError:
        return False


def samme_websted(adresse: str, base: str) -> bool:
    """Om adressen hører til samme websted som base: samme vært (med og uden www.) eller et
    underdomæne af base-værten uden www., fx kundeservice.firma.dk for www.firma.dk, og samme port.
    For IP-adresser gælder kun samme vært."""
    a, b = _vaert_og_port(adresse), _vaert_og_port(base)
    if a is None or b is None or a[1] != b[1]:
        return False
    if a[0] == b[0]:
        return True
    if _er_ip(a[0]) or _er_ip(b[0]) or "." not in b[0]:
        return False
    return a[0].endswith("." + b[0])


def mappenavn(adresse: str, dag) -> str:
    return "agenttjek-%s-%s" % (uden_www(urlsplit(adresse).hostname), dag.isoformat())


SPORING = re.compile(r"^(?:_gl|gclid|fbclid|utm_\w*)$", re.I)


def uden_sporing(forespoergsel: str) -> str:
    """Fjerner sporingsparametre (_gl, utm_*, gclid, fbclid) fra forespørgslen efter ?, så samme
    side ikke hentes to gange. Resten bliver stående i samme rækkefølge."""
    dele = [d for d in (forespoergsel or "").split("&")
            if d and not SPORING.match(unquote(d.split("=", 1)[0]).strip())]
    return "&".join(dele)


def _url_noegle(adresse: str):
    d = urlsplit(adresse)
    sti = re.sub(r"/(index|default)\.(html?|php|aspx?)$", "", d.path, flags=re.I).rstrip("/")
    return vaert_noegle(adresse) + (sti, uden_sporing(d.query))


def _endelse(sti: str) -> str:
    sidste = sti.rsplit("/", 1)[-1]
    return sidste.rsplit(".", 1)[-1].lower() if "." in sidste else ""


def _tilfoej_pdf(pdf: list, tekst: str, adresse: str) -> None:
    if all(p["adresse"] != adresse for p in pdf):
        pdf.append({"tekst": tekst or Path(unquote(urlsplit(adresse).path)).name, "adresse": adresse})


def _emner(hoestak: str) -> list:
    return [(vaegt, emne) for emne, vaegt, ordene in NOEGLEORD if any(o in hoestak for o in ordene)]


def _point(adresse: str, tekst: str):
    """Giver (point, emne) for et link. Emnet tages fra linkteksten, ellers fra adressen.

    Linktekst, der præcist er et nøgleord, vægter mest; kampagneord, login og lange
    adresser med tal trækker ned."""
    sti = unquote(urlsplit(adresse).path).lower()
    sti_ord = re.sub(r"[-_/.+]+", " ", sti)
    ren = " ".join(re.sub(r"[\W_]+", " ", (tekst or "").lower()).split())
    hoestak = sti_ord + " " + ren
    point = sum(vaegt for vaegt, _ in _emner(hoestak))
    fra_tekst = _emner(ren) or _emner(sti_ord)
    emne = max(fra_tekst, key=lambda x: x[0])[1] if fra_tekst else ""
    if ren in EKSAKTE:
        point += EKSAKT_POINT
        emne = EKSAKTE[ren]
    if any(o in hoestak for o in NEGATIVE):
        point -= 5
    if KAMPAGNE.search(hoestak):
        point -= 8
    if re.search(r"\d{4,}", sti) or (len(sti) > 40 and re.search(r"\d", sti)):
        point -= 4
    return point, emne


def vaelg_undersider(links, base: str):
    """Vælger undersider ud fra forsidens links (adresse og linktekst), bedste match først.

    Giver (sider, pdf): sider er [(adresse, linktekst)] på samme websted (samme vært med og
    uden www. og dens underdomæner, se samme_websted), uden forsiden, dubletter, mailto:, tel:,
    billeder og filer, og højst MAKS_PR_EMNE sider pr. emne; pdf er [{"tekst", "adresse"}] med
    PDF-links, som ikke læses.
    """
    set_foer = {_url_noegle(base)}
    kandidater, pdf = [], []
    for nr, (adresse, tekst) in enumerate(links):
        d = urlsplit(adresse)
        if d.scheme.lower() not in ("http", "https"):
            continue
        endelse = _endelse(d.path)
        if endelse == "pdf":
            _tilfoej_pdf(pdf, tekst, urlunsplit((d.scheme, d.netloc, d.path, d.query, "")))
            continue
        if endelse in SPRING_OVER or not samme_websted(adresse, base):
            continue
        rent = urlunsplit((d.scheme, d.netloc, d.path or "/", uden_sporing(d.query), ""))
        noegle = _url_noegle(rent)
        if noegle in set_foer:
            continue
        set_foer.add(noegle)
        dybde = len([x for x in d.path.split("/") if x])
        point, emne = _point(rent, tekst)
        kandidater.append((-point, dybde, nr, rent, tekst, emne))
    kandidater.sort()
    sider, pr_emne = [], {}
    for k in kandidater:
        if k[5]:
            if pr_emne.get(k[5], 0) >= MAKS_PR_EMNE:
                continue
            pr_emne[k[5]] = pr_emne.get(k[5], 0) + 1
        sider.append((k[3], k[4]))
    return sider, pdf


def sidenavn(adresse: str, nr: int) -> str:
    if nr == 1:
        return "forside"
    sti = unquote(urlsplit(adresse).path).rstrip("/")
    navn = sti.rsplit("/", 1)[-1] if sti else ""
    navn = re.sub(r"\.(html?|php|aspx?|jsp|cfm)$", "", navn, flags=re.I).lower()
    navn = navn.replace("æ", "ae").replace("ø", "oe").replace("å", "aa")
    navn = re.sub(r"[^a-z0-9]+", "-", navn).strip("-")[:40].strip("-")
    return navn or "side"


# ---------- netværk ----------

class NetvaerksFejl(Exception):
    """Siden kunne ikke nås (DNS, forbindelse, timeout, certifikat)."""


class Svar:
    def __init__(self, adresse: str, status: int, headers: dict, data: bytes):
        self.adresse, self.status, self.headers, self.data = adresse, status, headers, data

    @property
    def type(self) -> str:
        return self.headers.get("content-type", "").lower()

    def tekst(self) -> str:
        return dekod(self.data, self.type)


class _Omdirigering(urllib.request.HTTPRedirectHandler):
    """Følger omdirigeringer (også 308 på ældre Python), men kun til tilladte værter."""

    def __init__(self, tilladte=None):
        super().__init__()
        self.tilladte = tilladte

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if self.tilladte is not None and vaert_noegle(newurl) not in self.tilladte:
            raise urllib.error.URLError("siden omdirigerer til en anden vært (%s), som vi ikke følger"
                                        % urlsplit(newurl).hostname)
        return super().redirect_request(req, fp, 307 if code == 308 else code, msg, headers, newurl)

    http_error_308 = urllib.request.HTTPRedirectHandler.http_error_302


def _headers(h) -> dict:
    return {k.lower(): v for k, v in (h.items() if h is not None else [])}


def _forklar(e) -> str:
    grund = getattr(e, "reason", e)
    if isinstance(grund, str):
        return grund
    if isinstance(grund, socket.gaierror):
        return "adressen kunne ikke findes (DNS-opslaget fejlede)"
    if isinstance(grund, ConnectionRefusedError):
        return "serveren afviste forbindelsen (der svarer ingen på adressen)"
    if isinstance(grund, (socket.timeout, TimeoutError)):
        return "serveren svarede ikke inden for %d sekunder" % TIMEOUT_SEK
    if isinstance(grund, ssl.SSLError):
        return ("sikkerhedscertifikatet (https) kunne ikke godkendes; enten er sidens certifikat ugyldigt, "
                "eller også mangler denne Python sine rodcertifikater (på Mac med Python fra python.org: kør "
                "'Install Certificates.command')")
    if isinstance(grund, ConnectionResetError):
        return "serveren afbrød forbindelsen"
    return "netværksfejl (%s)" % grund


URL_SIKRE = "/%:@!$&'()*+,;=-._~"


def kod_adresse(adresse: str) -> str:
    """Procent-koder æøå, mellemrum og andre tegn uden for ASCII i sti og forespørgsel (og æøå i værten)."""
    try:
        d = urlsplit(adresse)
    except ValueError:
        return adresse
    netloc = d.netloc
    if any(ord(t) > 127 for t in netloc):
        try:
            netloc = netloc.encode("idna").decode("ascii")
        except UnicodeError:
            pass
    return urlunsplit((d.scheme, netloc, quote(d.path, safe=URL_SIKRE), quote(d.query, safe=URL_SIKRE + "?"), ""))


def pak_ud(data: bytes, kodning: str) -> bytes:
    """Pakker gzip og deflate ud (højst MAKS_BYTES). Ukendt eller ødelagt pakning: data, som de er."""
    kodning = (kodning or "").strip().lower()
    if kodning in ("gzip", "x-gzip"):
        forsoeg = (16 + zlib.MAX_WBITS,)
    elif kodning == "deflate":
        forsoeg = (zlib.MAX_WBITS, -zlib.MAX_WBITS)  # med zlib-hoved, ellers rå deflate
    else:
        return data
    for wbits in forsoeg:
        try:
            return zlib.decompressobj(wbits).decompress(data, MAKS_BYTES)
        except zlib.error:
            continue
    return data


def hent_url(adresse: str, tilladte=None, timeout: float = TIMEOUT_SEK) -> Svar:
    """Henter én adresse med vores brugeragent. Giver et Svar, også ved 4xx og 5xx.
    Rejser NetvaerksFejl, hvis siden ikke kan nås."""
    # Cookies gemmes inden for kaldet, så almindelige cookietjek (omdirigering med Set-Cookie) virker.
    opener = urllib.request.build_opener(_Omdirigering(tilladte), urllib.request.HTTPCookieProcessor())
    req = urllib.request.Request(kod_adresse(adresse), headers={
        "User-Agent": BRUGERAGENT,
        "Accept": "text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.8",
        "Accept-Language": "da,en;q=0.8",
    })
    try:
        with opener.open(req, timeout=timeout) as r:
            h = _headers(r.headers)
            return Svar(r.geturl(), r.getcode(), h, pak_ud(r.read(MAKS_BYTES), h.get("content-encoding", "")))
    except urllib.error.HTTPError as e:
        try:
            data = e.read(MAKS_BYTES)
        except Exception:
            data = b""
        h = _headers(e.headers)
        return Svar(e.geturl() or adresse, e.code, h, pak_ud(data, h.get("content-encoding", "")))
    except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError) as e:
        raise NetvaerksFejl(_forklar(e))


_sidste_kald = [0.0]


def laes_robots(adresse: str):
    """Henter robots.txt for adressens vært. Giver (tekst, tilstand, grund), hvor tilstand er
    "findes", "html" (svarede med en HTML-side), "mangler" eller "ukendt" (kunne ikke læses: 401,
    403, 429, 5xx eller netværksfejl; grund siger hvorfor)."""
    d = urlsplit(adresse)
    try:
        svar = hent_hoefligt("%s://%s/robots.txt" % (d.scheme, d.netloc))
    except NetvaerksFejl as e:
        return "", "ukendt", str(e)
    if svar.status == 200 and not er_html(svar):
        return svar.tekst(), "findes", ""
    if svar.status == 200:
        return "", "html", ""
    if svar.status >= 500 or svar.status in (401, 403, 429):  # 401 og 403 er ofte en firewall, ikke ingen regler
        return "", "ukendt", "serveren svarede med statuskode %d" % svar.status
    return "", "mangler", ""


def hent_hoefligt(adresse: str, tilladte=None) -> Svar:
    """Venter, så der går mindst PAUSE_SEK mellem kald, og henter så adressen."""
    vent = _sidste_kald[0] + PAUSE_SEK - time.monotonic()
    if vent > 0:
        time.sleep(vent)
    try:
        return hent_url(adresse, tilladte)
    finally:
        _sidste_kald[0] = time.monotonic()


LATIN1_NAVNE = ("iso8859-1", "ascii")  # codecs-navne for iso-8859-1, latin1, l1, us-ascii og lignende
IKKE_TEGNSAET = ("punycode", "idna", "unicode-escape", "raw-unicode-escape")


def dekod(data: bytes, content_type: str = "") -> str:
    """Browsere læser iso-8859-1, latin1 og ascii som cp1252 (tankestreger, € og krøllede anførselstegn),
    så det gør vi også."""
    kandidater = []
    m = re.search(r"charset=[\"']?([\w-]+)", content_type or "", re.I)
    if m:
        kandidater.append(m.group(1))
    m = re.search(rb"<meta[^>]+charset=[\"']?([\w-]+)", data[:4096], re.I)
    if m:
        kandidater.append(m.group(1).decode("ascii", "ignore"))
    for k in kandidater + ["utf-8", "cp1252"]:
        try:
            navn = codecs.lookup(k).name
        except LookupError:
            continue
        if navn in IKKE_TEGNSAET:
            continue
        for tegnsaet in (("cp1252", "latin-1") if navn in LATIN1_NAVNE else (navn,)):
            try:
                return data.decode(tegnsaet)
            except (UnicodeError, ValueError):
                continue
    return data.decode("utf-8", "replace")


def er_html(svar: Svar) -> bool:
    if "html" in svar.type:
        return True
    start = svar.data[:1024].lstrip(b"\xef\xbb\xbf \t\r\n").lower()
    return start.startswith(b"<!doctype html") or start.startswith(b"<html") or b"<html" in start[:300]


def js_tegn(html: str) -> list:
    lav = (html or "").lower()
    return [navn for navn, soeg in JS_TEGN if any(s in lav for s in soeg)]


def er_udfordring(html: str, ord_: int) -> bool:
    lav = (html or "")[:30000].lower()
    return ord_ < GRAENSE_ORD and any(t in lav for t in UDFORDRING)


# ---------- oversigt ----------

def laes_spoergsmaal() -> list:
    try:
        fundne = re.findall(r"^##\s*(s\d+)\s*:\s*(.+?)\s*$", faelles.laes_tekst(SPOERGSMAAL_FIL), flags=re.M)
        if fundne:
            return fundne
    except OSError:
        pass
    return STANDARD_SPOERGSMAAL


def _bot(b: dict) -> str:
    return "%s (%s, %s: %s)" % (b["navn"], b["ejer"], b["slags"], SLAGS_FORKLARING.get(b["slags"], ""))


def lav_oversigt(fakta: dict, mappe: Path) -> str:
    l = []
    adr = fakta.get("endelig_adresse") or fakta["adresse"]
    r = fakta["robots"]
    l += ["# Agenttjek: %s" % adr, "",
          "Hentet %s af hent.py, uden JavaScript, sådan som en AI-assistent typisk læser siden. "
          "Mappen er %s." % (fakta["hentet"].replace("T", " kl. "), mappe), "", "## Siderne", ""]
    if fakta["sider"]:
        l += ["Teksten fra hver side ligger i sider/. Øverst i hver fil står adressen, tidspunktet og antal ord.",
              "", "| Fil | Ord | Titel | Adresse |", "|---|---|---|---|"]
        for s in fakta["sider"]:
            l.append("| sider/%s | %s | %s | %s |" % (s["fil"], _ord_tekst(s), (s["titel"] or "").replace("|", "\\|"),
                                                    s["adresse"]))
        if any(s.get("ord_gemt", s["ord"]) < s["ord"] for s in fakta["sider"]):
            l += ["", "Lange sider er gemt med de første %d og de sidste %d ord. Linjen \"[... N ord i midten er "
                  "sprunget over ...]\" viser, hvor der mangler tekst." % (ORD_FOERST, ORD_SIDST)]
        hoved = {uden_www(urlsplit(fakta["adresse"]).hostname), uden_www(urlsplit(adr).hostname)}
        under = sorted({uden_www(urlsplit(s["adresse"]).hostname) for s in fakta["sider"]} - hoved)
        if under:
            l += ["", "Nogle af siderne ligger på et underdomæne af samme websted: %s. AI-bots herunder er kun "
                  "vurderet ud fra hovedværtens robots.txt." % ", ".join(under)]
    elif r["alle_lukket"]:
        l.append("Ingen sider er hentet, fordi robots.txt lukker alle programmer ude.")
    elif fakta["afvist"]:
        l.append("Ingen sider er hentet, fordi forsiden afviste os. Se problemerne herunder.")
    else:
        l.append("Ingen sider er hentet, fordi forsiden ikke kunne hentes. Se problemerne herunder.")
    l += ["", "## Det fandt vi", ""]
    forklaring = "robots.txt (filen, hvor en hjemmeside fortæller programmer, hvad de må hente)"
    if any(f.startswith("robots.txt kunne ikke hentes") for f in fakta["fejl"]):
        l.append("- %s kunne ikke hentes, så vi ved ikke, hvilke AI-bots den lukker ude." % forklaring)
    elif not r["findes"]:
        l.append("- %s findes ikke, så alle AI-bots må hente siden." % forklaring)
    elif r["alle_lukket"] and any(b["status"] in ("åben", "delvist") for b in r["bots"]):
        # Nogle bots har deres egen regel, der åbner: sig ikke, at kundernes assistenter er lukket ude.
        l.append("- %s lukker alle programmer ude (User-agent: * med Disallow: /), undtagen disse AI-bots, der har "
                 "deres egen regel og må hente siden: %s. Derfor har vi ikke hentet nogen sider."
                 % (forklaring, "; ".join(_bot(b) for b in r["bots"] if b["status"] in ("åben", "delvist"))))
    elif r["alle_lukket"]:
        l.append("- %s lukker alle programmer ude (User-agent: * med Disallow: /). Derfor har vi ikke hentet "
                 "nogen sider, og en AI-assistent, der følger reglerne, kan heller ikke læse siden." % forklaring)
    else:
        lukket = [b for b in r["bots"] if b["status"] == "lukket"]
        delvist = [b for b in r["bots"] if b["status"] == "delvist"]
        aabne = [b for b in r["bots"] if b["status"] == "åben"]
        if lukket:
            l.append("- %s lukker disse AI-bots ude: %s." % (forklaring, "; ".join(_bot(b) for b in lukket)))
        else:
            l.append("- %s lukker ingen af de kendte AI-bots ude." % forklaring)
        if delvist:
            l.append("- Disse AI-bots har egne regler, men må hente forsiden: %s."
                     % "; ".join(_bot(b) for b in delvist))
        if aabne:
            l.append("- Disse AI-bots må hente siden: %s." % ", ".join(b["navn"] for b in aabne))
    if r["sitemaps"]:
        l.append("- robots.txt peger på sitemap: %s." % ", ".join(r["sitemaps"]))
    js = fakta["javascript"]
    jsforklaring = "JavaScript (kode, som browseren kører for at bygge siden)"
    if fakta["sider"]:
        if js["afhaenger"]:
            l.append("- %s: forsiden har kun %d ord uden JavaScript og tegn på en JavaScript-app (%s). En "
                     "AI-assistent, der ikke kører JavaScript, ser næsten intet." % (jsforklaring, js["ord_uden_js"],
                                                                                   ", ".join(js["tegn"])))
        else:
            l.append("- %s: forsiden har %d ord uden JavaScript, så teksten kan læses uden JavaScript."
                     % (jsforklaring, js["ord_uden_js"]))
        l.append("- Tekst, der først vises med JavaScript, er ikke med i sider/, og en assistent uden "
                 "JavaScript ser den heller ikke.")
    if fakta["sider"]:
        l.append("- llms.txt (en ny, frivillig oversigtsfil til AI-assistenter): %s. Det er helt almindeligt "
                 "ikke at have den." % ("findes" if fakta["llms_txt"] else "findes ikke"))
    else:
        l.append("- llms.txt (en ny, frivillig oversigtsfil til AI-assistenter): ikke tjekket, fordi ingen sider "
                 "er hentet.")
    if fakta["schema_typer"]:
        l.append("- Strukturerede data (schema.org, en usynlig beskrivelse af virksomheden i sidens kode): %s. "
                 "Åbningstider står %si de strukturerede data." % (", ".join(fakta["schema_typer"]),
                                                                  "" if fakta.get("schema_aabningstider") else "ikke "))
    elif fakta["sider"]:
        l.append("- Strukturerede data (schema.org, en usynlig beskrivelse af virksomheden i sidens kode): ingen.")
    if fakta["cloudflare"]:
        l.append("- Cloudflare (en tjeneste foran mange hjemmesider, som kan blokere AI-bots): siden ligger bag "
                 "Cloudflare. Om AI-bots bliver blokeret der, kan kun virksomheden selv se.")
    else:
        l.append("- Cloudflare (en tjeneste foran mange hjemmesider, som kan blokere AI-bots): ingen tegn på det.")
    l.append("- Siden afviste os: %s." % ("ja (se problemerne herunder)" if fakta["afvist"] else "nej"))
    if fakta["pdf"]:
        l.append("- PDF'er, ikke læst (AI-assistenter læser dem sjældent, og hent.py læser dem aldrig): %s. "
                 "Det, der kun står i en PDF, tæller som ikke fundet." % "; ".join(
                     "%s (%s)" % (p["tekst"], p["adresse"]) for p in fakta["pdf"]))
    else:
        l.append("- PDF'er: ingen links til PDF'er.")
    if fakta["fejl"]:
        l += ["", "Problemer under hentningen:"] + ["- %s" % f for f in fakta["fejl"]]
    l += ["", "## Spørgsmålene", ""]
    l += ["- %s: %s" % (i, t) for i, t in laes_spoergsmaal()]
    l += ["", "Vejledningen til grøn, gul, rød og grå står i spoergsmaal.md (%s)." % SPOERGSMAAL_FIL, "",
          "## Det skal du gøre nu", ""]
    if not fakta["sider"]:
        l.append("Der er ingen sider at citere, så alle spørgsmål bliver røde (uden citater).")
    l.append("Læs nu alle filerne i sider/ og spoergsmaal.md, og skriv svar.json i denne mappe. Brug kun "
             "ordrette citater fra filerne i sider/, og skriv intet, der ikke står der. Kør derefter "
             "lav_rapport.py med denne mappe.")
    return "\n".join(l) + "\n"


MAKS_ORD_SIDE = 2500  # lange sider gemmes med de første ORD_FOERST og de sidste ORD_SIDST ord
ORD_FOERST = 1800
ORD_SIDST = 700


def afkort(tekst: str):
    """Giver (tekst, ord i alt, ord gemt). En side over MAKS_ORD_SIDE ord gemmes med de første
    ORD_FOERST og de sidste ORD_SIDST ord (sidefoden med adresse og åbningstider står ofte sidst)
    og en linje imellem, der siger, hvor mange ord der er sprunget over."""
    ord_ = [m for m in re.finditer(r"\S+", tekst or "") if any(t.isalnum() for t in m.group(0))]
    i_alt = len(ord_)
    if i_alt <= MAKS_ORD_SIDE:
        return tekst, i_alt, i_alt
    foer = tekst[:ord_[ORD_FOERST - 1].end()].rstrip()
    efter = tekst[ord_[i_alt - ORD_SIDST].start():].lstrip()
    return ("%s\n[... %d ord i midten er sprunget over ...]\n%s" % (foer, i_alt - ORD_FOERST - ORD_SIDST, efter),
            i_alt, ORD_FOERST + ORD_SIDST)


def _ord_tekst(info: dict, skille: str = " ") -> str:
    if info.get("ord_gemt", info["ord"]) == info["ord"]:
        return str(info["ord"])
    return "%d (gemt%s%d)" % (info["ord"], skille, info["ord_gemt"])


def _skriv_alt(mappe: Path, fakta: dict, sider: list) -> None:
    sidemappe = mappe / "sider"
    sidemappe.mkdir(parents=True, exist_ok=True)
    for gammel in sidemappe.glob("[0-9][0-9]-*.txt"):  # sider fra en tidligere kørsel
        gammel.unlink()
    for info, tekst, hentet in sider:
        tekst, info["ord"], info["ord_gemt"] = afkort(tekst)
        faelles.skriv_tekst(sidemappe / info["fil"], "Adresse: %s\nHentet: %s\nOrd: %s\n\n%s\n"
                            % (info["adresse"], hentet, _ord_tekst(info, ": "), tekst))
    fakta["sider"] = [info for info, _, _ in sider]
    faelles.skriv_json(mappe / "fakta.json", fakta)
    faelles.skriv_tekst(mappe / "oversigt.md", lav_oversigt(fakta, mappe))


def _afslut(mappe: Path, fakta: dict, sider: list, kode: int = 0) -> int:
    try:
        _skriv_alt(mappe, fakta, sider)
    except OSError as e:
        print("Fejl: kunne ikke skrive i mappen %s (%s). Vælg en anden mappe med --mappe." % (mappe, e),
              file=sys.stderr)
        return 2
    r = fakta["robots"]
    lukket = ["%s (%s)" % (b["navn"], b["slags"]) for b in r["bots"] if b["status"] == "lukket"]
    print("Hentede %d sider fra %s uden JavaScript." % (len(sider), fakta["endelig_adresse"]))
    print("Mappe: %s" % mappe)
    if r["alle_lukket"]:
        print("robots.txt lukker alle programmer ude, så ingen sider er hentet.")
    elif kode == 3:
        print("Forsiden kunne ikke hentes, så der er ingen sider. Mappen har alligevel fakta.json og "
              "oversigt.md, så rapporten kan forklare det.")
    elif r["findes"] is None:
        print("robots.txt kunne ikke læses, så vi ved ikke, hvilke AI-bots den lukker ude.")
    else:
        print("Lukket ude i robots.txt: %s" % (", ".join(lukket) or "ingen af de kendte AI-bots"))
    if kode != 3:
        print("llms.txt: %s. JavaScript nødvendig: %s. Cloudflare: %s. Afvist: %s. PDF'er ikke læst: %d."
              % ("ja" if fakta["llms_txt"] else "nej", "ja" if fakta["javascript"]["afhaenger"] else "nej",
                 "ja" if fakta["cloudflare"] else "nej", "ja" if fakta["afvist"] else "nej", len(fakta["pdf"])))
    for f in fakta["fejl"]:
        print("Bemærk: %s" % f)
    print("Næste skridt: læs %s" % (mappe / "oversigt.md"))
    return kode


# ---------- kørsel ----------

class _Parser(argparse.ArgumentParser):
    def error(self, message):
        if "required" in message:
            message = "der mangler en webadresse"
        elif "unrecognized" in message:
            message = "ukendte argumenter: " + message.split(":", 1)[-1].strip()
        elif "expected one argument" in message:
            message = "--mappe skal efterfølges af en sti"
        sys.stderr.write("Fejl: forkert brug af hent.py (%s).\n%s\n" % (message, BRUG))
        raise SystemExit(2)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else list(argv)
    if any(a in ("-h", "--help", "--hjaelp") for a in argv):
        print(__doc__)
        return 0
    parser = _Parser(prog="hent.py", add_help=False)
    parser.add_argument("webadresse")
    parser.add_argument("--mappe")
    try:
        args = parser.parse_args(argv)
    except SystemExit as e:
        return int(e.code or 0)
    try:
        start = normaliser_adresse(args.webadresse)
    except ValueError as e:
        print("Fejl: %s.\n%s" % (e, BRUG), file=sys.stderr)
        return 2
    try:
        import robots_tjek
    except ImportError:
        print("Fejl: robots_tjek.py mangler ved siden af hent.py i %s. Installér hele skillen igen." % HER,
              file=sys.stderr)
        return 2
    try:
        bots = faelles.laes_json(BOTS_FIL)["bots"]
    except (OSError, ValueError, KeyError) as e:
        print("Fejl: kunne ikke læse listen over AI-bots i %s (%s)." % (BOTS_FIL, e), file=sys.stderr)
        return 2

    nu = datetime.now().replace(microsecond=0)
    mappe = (Path(args.mappe).expanduser() if args.mappe else Path.cwd() / mappenavn(start, nu.date())).absolute()
    fejl = []
    fakta = {
        "adresse": start, "endelig_adresse": start, "hentet": nu.isoformat(),
        "robots": {"findes": False, "alle_lukket": False, "bots": [], "sitemaps": []},
        "llms_txt": False, "schema_typer": [], "schema_aabningstider": False,
        "javascript": {"ord_uden_js": 0, "tegn": [], "afhaenger": False},
        "cloudflare": False, "afvist": False, "sider": [], "pdf": [], "fejl": fejl,
    }
    d = urlsplit(start)

    # 1. robots.txt (401, 403, 429, 5xx eller netværksfejl: vi ved ikke, hvad den siger, så findes er null)
    robots_tekst, tilstand, ukendt = laes_robots(start)
    if tilstand == "findes":
        fakta["robots"]["findes"] = True
    elif tilstand == "html":
        fejl.append("robots.txt svarede med en HTML-side, så vi regner med, at der ingen robots.txt er.")
    if ukendt:
        fejl.append("robots.txt kunne ikke hentes: %s." % ukendt)
        fakta["robots"]["findes"] = None
    else:
        vurdering = robots_tjek.vurder(robots_tekst, bots)
        fakta["robots"].update(alle_lukket=bool(vurdering["alle_lukket"]), bots=vurdering["bots"],
                               sitemaps=list(vurdering["sitemaps"]))
    if fakta["robots"]["alle_lukket"]:
        return _afslut(mappe, fakta, [])

    robots_pr_vaert = {}  # robots.txt for underdomæner; hentes, før den første side der hentes

    def regler_for(adresse: str) -> str:
        noegle = vaert_noegle(adresse)
        if noegle in vaerter:
            return robots_tekst  # AI-bots i fakta.json gælder kun hovedværtens robots.txt
        if noegle not in robots_pr_vaert:
            tekst, tilstand, grund = laes_robots(adresse)
            navn = urlsplit(adresse).hostname
            if tilstand == "ukendt":
                fejl.append("robots.txt på underdomænet %s kunne ikke hentes: %s. Som for hovedværten har vi "
                            "alligevel hentet sider der." % (navn, grund))
            elif tilstand == "html":
                fejl.append("robots.txt på underdomænet %s svarede med en HTML-side, så vi regner med, at der "
                            "ingen robots.txt er." % navn)
            robots_pr_vaert[noegle] = tekst
        return robots_pr_vaert[noegle]

    def tilladt(adresse: str) -> bool:
        regler = regler_for(adresse)
        if not regler:
            return True
        u = urlsplit(adresse)
        sti = (u.path or "/") + ("?" + u.query if u.query else "")
        return robots_tjek.vurder(regler, [EGEN_BOT], sti)["bots"][0]["status"] != "lukket"

    # 2. forsiden
    try:
        svar = hent_hoefligt(start)
    except NetvaerksFejl as e:
        print("Kunne ikke hente forsiden %s: %s. Tjek, at adressen er stavet rigtigt, og at siden er oppe, "
              "og prøv igen." % (start, e), file=sys.stderr)
        # Mappen laves alligevel, så skillen kan lave en rapport, der forklarer det.
        fejl.append("Forsiden kunne ikke hentes: %s." % e)
        return _afslut(mappe, fakta, [], kode=3)
    fakta["endelig_adresse"] = svar.adresse
    fakta["cloudflare"] = "cloudflare" in svar.headers.get("server", "").lower() or "cf-ray" in svar.headers
    html = svar.tekst()
    analyse = faelles.analyser_html(html, svar.adresse)
    ord_ = faelles.antal_ord(analyse["tekst"])
    if svar.status in (403, 429, 503) or (svar.status == 200 and er_udfordring(html, ord_)):
        fakta["afvist"] = True
        fejl.append("Forsiden afviste os (statuskode %d%s), så vi har ikke hentet nogen sider. En AI-assistent "
                    "bliver sikkert også afvist." % (svar.status, " med en udfordringsside" if svar.status == 200
                                                     else ""))
        return _afslut(mappe, fakta, [])
    if not 200 <= svar.status < 300:  # kun 2xx tæller som hentet
        if 300 <= svar.status < 400 and "location" in svar.headers:
            grund = ("siden sendte os videre i ring, måske fordi den kræver cookies eller JavaScript "
                     "(statuskode %d)" % svar.status)
        elif 300 <= svar.status < 400:
            grund = "siden sendte os videre uden at sige hvorhen (statuskode %d)" % svar.status
        else:
            grund = "serveren svarede med statuskode %d" % svar.status
        print("Kunne ikke hente forsiden %s: %s. Tjek adressen i en browser, og prøv igen." % (start, grund),
              file=sys.stderr)
        fejl.append("Forsiden kunne ikke hentes: %s." % grund)
        return _afslut(mappe, fakta, [], kode=3)
    tegn = js_tegn(html)
    fakta["javascript"] = {"ord_uden_js": ord_, "tegn": tegn, "afhaenger": ord_ < GRAENSE_ORD and bool(tegn)}
    typer, tider = list(analyse["schema_typer"]), analyse["schema_aabningstider"]
    sider = [({"fil": "01-forside.txt", "adresse": svar.adresse, "status": svar.status, "ord": ord_,
               "titel": analyse["titel"]}, analyse["tekst"], datetime.now().replace(microsecond=0).isoformat())]
    set_tekster = {faelles.normaliser(analyse["tekst"])}
    vaerter = {vaert_noegle(start), vaert_noegle(svar.adresse)}
    e = urlsplit(svar.adresse)
    rod = "%s://%s" % (e.scheme, e.netloc)

    # 3. llms.txt (mange sider svarer 200 med forsiden på ukendte adresser)
    if tilladt(rod + "/llms.txt"):
        try:
            s = hent_hoefligt(rod + "/llms.txt", vaerter)
            fakta["llms_txt"] = s.status == 200 and not er_html(s) and bool(s.data.strip())
        except NetvaerksFejl as fejlen:
            fejl.append("llms.txt kunne ikke hentes: %s." % fejlen)

    # 4. undersider
    kandidater, pdf = vaelg_undersider(analyse["links"], svar.adresse)
    forsoeg = 1
    for adresse, linktekst in kandidater:
        if forsoeg >= MAKS_SIDER:
            break
        if not tilladt(adresse):
            fejl.append("%s er lukket for programmer i robots.txt, så vi har ikke hentet den." % adresse)
            continue
        forsoeg += 1
        try:
            s = hent_hoefligt(adresse, vaerter | {vaert_noegle(adresse)})
        except NetvaerksFejl as fejlen:
            fejl.append("%s kunne ikke hentes: %s." % (adresse, fejlen))
            continue
        if s.status != 200:
            fejl.append("%s svarede med statuskode %d." % (adresse, s.status))
            continue
        if not er_html(s):
            if "pdf" in s.type:
                _tilfoej_pdf(pdf, linktekst, s.adresse)
            else:
                fejl.append("%s er ikke en HTML-side (%s), så vi har ikke læst den." % (adresse, s.type or "ukendt"))
            continue
        a = faelles.analyser_html(s.tekst(), s.adresse)
        noegle = faelles.normaliser(a["tekst"])
        if noegle in set_tekster:
            fejl.append("%s havde samme tekst som en side, vi allerede har (måske en blød 404), så den er "
                        "sprunget over." % adresse)
            continue
        set_tekster.add(noegle)
        nr = len(sider) + 1
        sider.append(({"fil": "%02d-%s.txt" % (nr, sidenavn(s.adresse, nr)), "adresse": s.adresse,
                       "status": s.status, "ord": faelles.antal_ord(a["tekst"]), "titel": a["titel"]},
                      a["tekst"], datetime.now().replace(microsecond=0).isoformat()))
        typer += [t for t in a["schema_typer"] if t not in typer]
        tider = tider or a["schema_aabningstider"]
        for u, t in a["links"]:
            if urlsplit(u).scheme.lower() in ("http", "https") and _endelse(urlsplit(u).path) == "pdf":
                _tilfoej_pdf(pdf, t, urlunsplit(urlsplit(u)._replace(fragment="")))
    fakta["schema_typer"], fakta["schema_aabningstider"], fakta["pdf"] = typer, tider, pdf
    return _afslut(mappe, fakta, sider)


if __name__ == "__main__":
    sys.exit(main())
