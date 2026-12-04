---
name: agenttjek
description: Tjekker, hvad en AI-assistent kan finde på en virksomheds hjemmeside, og laver en rapport til kunden. Brug den, når brugeren skriver "kør agenttjek på" efterfulgt af en webadresse, eller spørger, om ChatGPT, Claude, Copilot eller Perplexity kan finde svar på en virksomheds hjemmeside eller er lukket ude.
---

# Agenttjek

Skillen viser, hvad en AI-assistent som ChatGPT, Claude, Copilot eller Perplexity kan svare en kunde om en virksomhed ud fra virksomhedens egen hjemmeside. Den kaldes med én linje og én webadresse:

- `kør agenttjek på https://www.eksempel.dk` (`https://` må gerne mangle).
- `kør agenttjek på www.eksempel.dk i mappen "<sti>"`: samme, men kørselsmappen lægges i den nævnte mappe i stedet for i arbejdsmappen.

Scripts gør det tunge og tjekker, du læser og skriver. `hent.py` henter siderne, som en assistent ser dem (uden JavaScript), og tjekker robots.txt mod de kendte AI-bots. Du besvarer spørgsmålene kun med ordrette citater fra siderne. `lav_rapport.py` afviser svar, hvor et citat ikke står ordret på siden, og laver til sidst `rapport.html`, som kan printes som PDF.

## Før du går i gang

1. **Skillens mappe** (`<skill>`) er den mappe, denne fil ligger i; Claude Code skriver den øverst som "Base directory", når skillen indlæses. Har du fået filen på anden måde, fx i Vibe, så er det mappen, filen ligger i. Brug den fulde sti i alle kommandoer. Mangler en fil, du skal bruge, så sig, at hele mappen `agenttjek` skal kopieres til `~/.claude/skills/`, og stop uden at lede andre steder.
2. **Webadressen** (`<webadresse>`) er adressen fra beskeden. Står der ingen, så sig det, og stop.
3. **Python** (`<python>`): kør `python3 --version` alene. Svarer den ikke `Python 3.x`, så prøv `python --version` og derefter `py -3 --version`, hver for sig, og brug den første, der svarer `Python 3.x`. Svarer ingen, så sig, at Python 3 skal installeres, og stop.
4. **Stier** står altid i anførselstegn og med `/`, også på Windows, fx `"C:/Users/jonas/Documents/Kunder og møder"`.

### Scripts
- `<python> "<skill>/scripts/hent.py" "<webadresse>"`, med `--mappe "<sti>"` til sidst, når brugeren har nævnt en mappe: henter robots.txt, forsiden og op til ni undersider fra samme vært (højst 10 sider, med pause mellem kaldene). Laver kørselsmappen med `sider/` (én tekstfil pr. side; `01-forside.txt` er forsiden), `fakta.json` og `oversigt.md`. Det kan tage et par minutter: giv kommandoen en tidsgrænse på 5 minutter, hvis dit værktøj har en.
- `<python> "<skill>/scripts/lav_rapport.py" "<mappe>"`: tjekker `<mappe>/svar.json` og skriver `<mappe>/rapport.html`.
- Exitkode 0: i orden. 1: indholdet skal rettes; scriptet skriver en nummereret dansk liste, hvor hver linje nævner spørgsmålets id, og har intet skrevet. 2: forkert brug, fx en forkert sti, en manglende `svar.json` eller ugyldig JSON (beskeden siger hvor). 3: netværksfejl, siden svarede ikke (kun `hent.py`).
- Kør hver kommando alene og med fulde stier, aldrig med `cd ... &&`, `;`, `|`, løkker eller `echo "exit $?"`. Så dækker ét ja til Python det hele. Læs og skriv filer med dine egne værktøjer, ikke med `ls`, `cat`, `cp` eller `grep`.

## Forløb

1. Find `<skill>`, `<webadresse>` og `<python>` som ovenfor.
2. Kør `hent.py` på webadressen. Kørselsmappen (`<mappe>`) er den mappe, scriptet lavede, med `fakta.json` og `oversigt.md` i. Brug stien, som scriptet skriver den (normalt `agenttjek-<vært>-<ÅÅÅÅ-MM-DD>` i arbejdsmappen eller i mappen fra `--mappe`). Ved exit 3: se "Når siden ikke kan læses".
3. Læs `<mappe>/oversigt.md`, `<skill>/spoergsmaal.md` og ALLE filer i `<mappe>/sider/` helt, også de lange. Tjek, at du har læst hver side, `oversigt.md` nævner. Står `robots.alle_lukket` eller `afvist` som sand i `<mappe>/fakta.json`, så se "Når siden ikke kan læses".
4. Tag spørgsmålene ét ad gangen. Søg efter emnet på alle sider, ikke kun på den side, hvis navn passer, og vælg farve efter vejledningen ved spørgsmålet i `spoergsmaal.md` og indholdsreglerne herunder. Er vejledningen ved et spørgsmål mere præcis end reglerne, så følg vejledningen.
5. Skriv `<mappe>/svar.json` forfra efter formatet herunder.
6. Kør `lav_rapport.py` på `<mappe>`. Ved exit 1: ret kun `svar.json` efter listen. Ved exit 2: ret stien eller fejlen i JSON-filen. Kør igen, til den giver exit 0. Fejler et citat, så kopiér det igen tegn for tegn fra siden, eller vælg et andet; står svaret ikke ordret nogen steder, så ret farven.
7. Svar brugeren (se "Svaret i chatten").

## svar.json

```json
{
  "virksomhed": "Navnet, som det står på siden",
  "model": "Modellens navn, fx claude-opus-5-5",
  "svar": [
    {"id": "s1", "status": "grøn", "svar": "Kort svar, som assistenten ville give kunden.",
     "citater": [{"side": "01-forside.txt", "tekst": "ordret tekst fra siden"}],
     "raad": ""}
  ]
}
```

- Ét element pr. spørgsmål i `spoergsmaal.md` (normalt ti, `s1` til `s10`), hvert id præcis én gang og ingen andre.
- `status` er præcis `grøn`, `gul`, `rød` eller `grå`.
- `side` er filnavnet i `sider/`, fx `01-forside.txt`, ikke adressen.
- `citater` er altid med, også som `[]` ved rød. `raad` er altid med, også som `""` ved grøn og grå.
- Gyldig JSON i UTF-8. Anførselstegn inde i en tekst skrives `\"`.

## Indholdsregler (det vigtigste)

1. **Kun siderne.** Svar som en AI-assistent ville svare en af virksomhedens kunder, men kun ud fra teksten i `sider/`. Gæt aldrig, og brug aldrig din egen viden om virksomheden, branchen eller det, der plejer at gælde. Lyder noget sandsynligt, men står det ikke på siderne, så kommer det ikke med.
2. **Det, assistenten ikke kunne læse, tæller ikke.** Står noget kun i en PDF, i et billede eller i indhold, der kræver JavaScript, så er det ikke i `sider/`: rød, og rådet siger, at det skal stå som tekst på siden. En linktekst eller en henvisning, fx til en PDF eller til handelsbetingelser, er ikke selve svaret; vejledningen i `spoergsmaal.md` siger, om det er gul eller rød. Gæt aldrig, hvad en PDF eller en side, der ikke er hentet, indeholder, heller ikke ud fra navnet.
3. **Uenighed er gul.** Siger to sider, eller to steder på samme side, noget forskelligt, så er det gul med begge citater, og rådet siger, hvad der skal rettes. Vælg aldrig selv, hvad der er rigtigt. Står der to forskellige åbningstider, så sig i `svar`, at de måske gælder forskellige ting, fx åbent og telefon, og lad rådet være, at siden skriver tydeligt, hvad hver tid gælder, ikke at tiderne skal være ens.
4. **Farverne.** Grøn: svaret står klart, med mindst ét citat. Gul: delvist, uklart, modstridende eller kun et sted, en kunde næppe finder; med citat og råd. Rød: står ikke på siderne; intet citat, men et råd. Grå: spørgsmålet passer ikke til virksomheden, og siderne viser det, fx en ren netbutik uden butik; `svar` siger hvorfor, gerne med et citat. Er du i tvivl mellem grå og rød, så vælg rød.
5. **Citater ordret.** Kopiér tegn for tegn fra teksten under de tre linjer øverst i sidefilen: samme store og små bogstaver, tal og tegnsætning, og ret aldrig stavefejl. Klip med `...` mellem dele, der hver står ordret og i samme rækkefølge som på siden. Hver del har 3 til 40 ord; er det vigtige kort, fx en mailadresse, så tag ordene omkring med. Citatet skal vise svaret.
6. **Korte, rolige tekster.** `svar` højst 45 ord i tredje person om virksomheden, ved navn eller som "de", fx "Tandklinikken tager imod nye patienter", og aldrig "I" eller "du" om kunden eller virksomheden. Ved rød siger `svar` kort, at assistenten ikke kan finde det på hjemmesiden. `raad` højst 30 ord til virksomheden med "I", konkret og roligt, fx "Skriv åbningstiderne som tekst på kontaktsiden." Ingen hype, ingen emojis og ingen tankestreger (lange streger mellem ord); bindestreg i ord som "AI-assistent" er i orden.
7. **Navne.** `virksomhed` er navnet, som det står på siden. `model` er navnet på den model, du er, fx "claude-opus-5-5" eller "mistral-large-4-0", ikke navnet på værktøjet (som Claude Code eller Vibe).

## Når siden ikke kan læses

Giver `hent.py` exit 3 (siden svarer ikke), eller står `robots.alle_lukket` eller `afvist` som sand i `fakta.json` (robots.txt lukker alle programmer ude, eller siden afviste os), så er der intet at svare ud fra, og det, der måtte ligge i `sider/`, er højst en afvisning. Lav alligevel rapporten, så kunden kan se hvorfor:

1. Skriv `svar.json` med alle spørgsmål som `rød`, `"citater": []`, svaret "Jeg kan ikke læse virksomhedens hjemmeside, så det kan jeg ikke svare på." og samme råd ved alle:
   - robots.txt lukker alt: "Jeres robots.txt lukker som udgangspunkt alle programmer ude. Tjek med jeres webbureau, om det er meningen, også for AI-assistenter, der henter siden for en kunde."
   - siden afviste os: "Spørg jeres webbureau, om hjemmesiden afviser besøg fra programmer. Gør den det, kan AI-assistenter heller ikke læse den."
   - siden svarede ikke: "Vi kunne ikke hente hjemmesiden. Tjek, at den kan åbnes udefra, så kører vi tjekket igen."
2. `virksomhed` er navnet fra siden, hvis det kan ses, ellers værten, fx `www.eksempel.dk`.
3. Kør `lav_rapport.py`, og sig til brugeren, hvad der skete, med scriptets besked.

Har `hent.py` ved exit 3 ikke lavet en kørselsmappe med `fakta.json`, så lav ingen filer: giv scriptets besked videre, og sig, at adressen skal tjekkes, før tjekket køres igen.

## Grænser

1. Kun offentlige sider: intet login, ingen formularer.
2. Ingen netværkskald ud over `hent.py`, og kun de sider, den henter. Hent ikke selv flere sider, PDF'er eller links, og brug ikke WebFetch eller websøgning, heller ikke for at tjekke et svar.
3. Rør kun kørselsmappen, og gem intet uden for den. Du skriver kun `svar.json`; `rapport.html` laver scriptet. Ret aldrig i `sider/`, `fakta.json` eller `oversigt.md`, heller ikke for at få et citat igennem, og lav ingen hjælpefiler.
4. Send intet nogen steder hen.
5. Stop aldrig halvvejs for at spørge. Gør det hele færdigt med det, der er, og stil eventuelle spørgsmål til sidst.

## Opfølgning

Beder brugeren bagefter om at rette et svar eller lave rapporten igen, så ret netop det i `svar.json`, og kør `lav_rapport.py` igen. Indholdsreglerne gælder stadig: et svar er kun grønt, når det står på de hentede sider. Er hjemmesiden rettet siden, så kør hele forløbet forfra.

## Svaret i chatten

Kort, på dansk, uden at gentage rapporten:

```
<virksomhed>: En AI-assistent fandt svaret på <N> af <antal> spørgsmål på hjemmesiden (<G> gule, <R> røde, <Gr> grå).
Vigtigst: <fund 1>. <fund 2>.
Rapport: "<fuld sti til rapport.html>"
```

`<N>` er antallet af grønne. De to fund er det, der betyder mest for virksomhedens kunder, fx at en bot, der henter siden for en kunde (slags `bruger` i `fakta.json`), er lukket ude i robots.txt, at siden afhænger af JavaScript, eller at kontakt eller priser ikke kan findes. Nævn bots ved navn, som de står i `fakta.json`. Kunne siden ikke læses, så er det første fund hvorfor. Slut med: "Åbn rapporten i en browser. Den kan printes eller gemmes som PDF fra browserens Udskriv. Læs den igennem, før kunden får den."
