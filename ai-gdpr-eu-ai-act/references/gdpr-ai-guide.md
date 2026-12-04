# GDPR og AI - Komplet Guide

**KRITISK: DYNAMISK OPSLAG OBLIGATORISK** - Denne fil er en NAVIGATIONSGUIDE, IKKE en lovkilde.
Du SKAL for HVERT run:
1. **HENTE den faktiske GDPR-tekst** via WebSearch ("GDPR Article [X] full text site:eur-lex.europa.eu") eller WebFetch paa eur-lex.europa.eu
2. **HENTE dansk implementering** via Retsinformation API: `GET /v1/lovgivning/2024/289/versions/latest/markdown` for databeskyttelsesloven
3. **SOEGE efter EDPB AI-retningslinjer**: "EDPB AI guidelines [aktuel aar]" + "EDPB opinion AI model [aktuel aar]"
4. **SOEGE efter haandhaevelse**: "GDPR AI enforcement fine [aktuel aar]" + "Datatilsynet AI [aktuel aar]"
5. **SOEGE efter Digital Omnibus GDPR-aendringer**: "Digital Omnibus GDPR amendments [aktuel aar]"
6. **ALDRIG citere tekst fra denne fil som lovtekst** - brug den KUN til at vide HVAD du skal slaa op

Alt indhold nedenfor er BASELINE-KONTEKST der kan vaere foraeldet. VERIFICER ALTID.

---

## Indholdsfortegnelse
1. [GDPR-kerneprincipper i AI-kontekst](#principper)
2. [Lovligt behandlingsgrundlag for AI (Art. 6)](#behandlingsgrundlag)
3. [Automatiserede afgoerelser og profilering (Art. 22)](#artikel22)
4. [Konsekvensanalyse / DPIA (Art. 35)](#dpia)
5. [Registreredes rettigheder i AI-kontekst](#rettigheder)
6. [Dataminimering og formaalsbegransning i AI](#minimering)
7. [Traeningsdata og samtykke](#traeningsdata)
8. [International dataoverfoorsel](#overfoorsel)
9. [EDPB-retningslinjer om AI](#edpb)
10. [Haandhaevelsessager](#haandhaevelse)

---

## 1. GDPR-kerneprincipper i AI-kontekst {#principper}

### Art. 5 - Principper for behandling
Alle AI-systemer der behandler personoplysninger SKAL overholde:

| Princip | Artikel | AI-konsekvens |
|---------|---------|--------------|
| **Lovlighed, rimelighed, gennemsigtighed** | 5(1)(a) | AI-afgoerelser skal have lovligt grundlag, vaere rimelige og forklarlige |
| **Formaalsbegransning** | 5(1)(b) | Data indsamlet til eet formaal maa ikke bruges til AI-traening uden kompatibelt formaal |
| **Dataminimering** | 5(1)(c) | AI-modeller maa KUN bruge data der er noedvendige - ikke "mere data = bedre model" |
| **Rigtighed** | 5(1)(d) | AI-traeningsdata SKAL vaere korrekte; bias i data er et rigtighedsproblem |
| **Opbevaringsbegransning** | 5(1)(e) | Traeningsdata skal slettes naar formaaalet er opfyldt |
| **Integritet og fortrolighed** | 5(1)(f) | Passende sikkerhed for data brugt i AI-systemer |
| **Ansvarlighed** | 5(2) | Dataansvarlig SKAL kunne DOKUMENTERE compliance |

---

## 2. Lovligt behandlingsgrundlag for AI (Art. 6) {#behandlingsgrundlag}

Enhver behandling af personoplysninger i AI kraever ET af foelgende grundlag:

### Art. 6(1)(a) - Samtykke
- **Kraev**: Frivilligt, specifikt, informeret og utvetydigt
- **AI-udfordring**: Svart at opnaa SPECIFIKT samtykke for komplekse AI-behandlinger
- **Tilbagetrekning**: Registrerede kan til enhver tid tilbagetraekkke samtykke - hvad sker med allerede traenet model?
- **Ulige magtforhold**: Samtykke er SJLDENT gyldigt i ansaettelsesforhold (jf. EDPB retningslinjer)
- **AI-specifikt**: Samtykke til traeningsdata kraever at den registrerede forstaar hvad traening indebarer

### Art. 6(1)(b) - Kontraktopfyldelse
- **Kraev**: Behandling noedvendig for at opfylde en kontrakt med den registrerede
- **AI-udfordring**: AI-anbefalinger og personalisering kan SJLDENT retfaerdiggoeres udelukkende herunder
- **Eksempel OK**: AI-chatbot der besvarer kundeservicespoergsmaal som del af tjenesten
- **Eksempel IKKE OK**: Brug af kundedata til at traene generelle AI-modeller

### Art. 6(1)(f) - Legitim interesse
- **Mest brugt til AI**: Ofte det primaere grundlag for AI-behandling i private virksomheder
- **KRAV**: Interesseafvejningstest (balancing test) SKAL gennemfoeres og dokumenteres
- **Tre betingelser**: (1) Legitim interesse eksisterer, (2) behandling er noedvendig, (3) interessen overstiger registreredes rettigheder
- **AI-specifikt**: Virksomhedens interesse i AI-innovation vs. registreredes forventning om privatlivsbeskyttelse
- **EDPB**: Den registrerede har RET TIL AT GOERE INDSIGELSE (Art. 21) naar behandling baseres paa legitim interesse

### Interesseafvejningstest for AI-systemer
Dokumenter foelgende:
1. **Hvad er den legitime interesse?** (f.eks. svindelforebyggelse, produktforbedring, personalisering)
2. **Er AI-behandling NOEDVENDIG?** (kan formaaalet opnaas uden AI/med mindre indgribende midler?)
3. **Afvejning**: Registreredes rimelige forventninger vs. virksomhedens interesse
4. **Saerlige hensyn**: Boern, saarbare grupper, folsomme data
5. **Foranstaltninger**: Pseudonymisering, aggregering, opt-out muligheder
6. **Konklusion**: Dokumenteret vurdering med dato og ansvarlig

### Art. 6(1)(e) - Offentlig interesse/myndighed
- Relevant for offentlige myndigheders brug af AI
- Kraever specifik lovhjelmel (jf. dansk databeskyttelseslov og BEK 100-101/2026)

---

## 3. Automatiserede afgoerelser og profilering (Art. 22) {#artikel22}

### Art. 22(1) - Hovedreglen
Den registrerede har ret til IKKE at vaere genstand for en afgoerelse, der UDELUKKENDE er baseret paa automatiseret behandling, herunder profilering, som har RETSVIRKNING eller TILSVARENDE VAESENTLIG PAAVIRKNING.

### Hvornaar gaelder Art. 22?
Tre betingelser der ALLE skal vaere opfyldt:
1. Afgorelsen er **udelukkende automatiseret** (ingen meningsfuld menneskelig involvering)
2. Den er baseret paa **profilering** eller anden automatiseret behandling
3. Den har **retsvirkning** eller **tilsvarende vaesentlig paavirkning**

### Eksempler paa "tilsvarende vaesentlig paavirkning"
- Automatisk afslag paa online kreditansoegning
- E-rekruttering uden menneskelig intervention
- Automatisk fastsaettelse af forsikringspraemie
- Automatisk afvisning af sociale ydelser
- Automatiseret moderation der begrenser brugere vaesentligt

### Art. 22(2) - Undtagelser (naar automatiserede afgoerelser ER tilladt)
Automatiserede afgoerelser er UNDTAGELSESVIS tilladt naar:
- **(a)** Noedvendig for indgaaelse/opfyldelse af kontrakt
- **(b)** Hjemlet i EU-/national lovgivning med passende beskyttelsesforanstaltninger
- **(c)** Baseret paa udtrykkeligt samtykke

### Art. 22(3) - Beskyttelsesforanstaltninger (ALTID paakreevet ved undtagelser)
Naar undtagelser bruges, SKAL den dataansvarlige implementere:
- **Ret til menneskelig intervention** - en fysisk person SKAL kunne gennemgaa afgorelsen
- **Ret til at udtrykke synspunkt** - den registrerede SKAL kunne argumentere
- **Ret til at anfaegte afgorelsen** - effektiv klagemulighed

### Art. 22(4) - Folsomme data
Automatiserede afgoerelser baseret paa saerlige kategorier (Art. 9) er KUN tilladt med:
- Udtrykkeligt samtykke, ELLER
- Vaesentlig offentlig interesse med passende beskyttelse

### "Meningsfuld menneskelig involvering" - EDPB-fortolkning
For at undgaa Art. 22-forbud ved at have en "human-in-the-loop":
- Mennesket SKAL have **reel beslutningskompetence** (ikke bare "rubber-stamping")
- Mennesket SKAL have **tilstraekkelig viden** til at forstaa AI-anbefalingen
- Mennesket SKAL have **mulighed for at afvige** fra AI-anbefalingen i praksis
- **Automatiseringsbias**: Blot at lade et menneske "godkende" AI-output er IKKE tilstraekkeligt hvis personen i praksis altid foelger AI'ens anbefaling

---

## 4. Konsekvensanalyse / DPIA (Art. 35) {#dpia}

### Hvornaar er DPIA OBLIGATORISK?
Art. 35(1): Naar behandling sandsynligvis indebarer **hoej risiko** for fysiske personers rettigheder og friheder.

### Art. 35(3) - DPIA er ALTID paakreevet ved:
- **(a)** Systematisk og omfattende evaluering af personlige aspekter baseret paa automatiseret behandling, inkl. **profilering**, der danner grundlag for afgoerelser med retsvirkning
- **(b)** Behandling i STORT OMFANG af saerlige kategorier (Art. 9) eller straffedomsdata (Art. 10)
- **(c)** Systematisk overvaagning af offentligt tilgaengeligt omraade i STORT OMFANG

### AI-scenarier der ALTID kraever DPIA
- AI-systemer der profilerer kunder for kreditvaerdighed
- AI-rekrutteringsvaertojer der screener ansoegere
- AI-overvaagning af medarbejdere
- AI-systemer der behandler sundhedsdata
- AI-baseret svindeldetektering
- AI-systemer der pavirker adgang til tjenester
- Brug af ansigtsgenkendelse
- AI i offentlig forvaltning (jf. BEK 868/2025 - OBLIGATORISK konsekvensanalyse)

### DPIA-indhold (Art. 35(7))
DPIA SKAL som minimum indeholde:
1. **Systematisk beskrivelse** af behandlingsaktiviteter og formaal, inkl. evt. legitim interesse
2. **Noedvendighedsvurdering**: Er behandlingen proportionel i forhold til formaaalet?
3. **Risikovurdering**: Risici for registreredes rettigheder og friheder
4. **Foranstaltninger**: Planlagte tiltag for at adressere risici, inkl. sikkerhedsforanstaltninger og mekanismer til at demonstrere compliance

### DPIA for AI - Udvidede elementer
Ud over Art. 35(7) boer AI-DPIA'er inkludere:
- **Databias-vurdering**: Er traeningsdata repraesentative? Er der kendte bias?
- **Forklarlighed**: Kan AI-systemets afgoerelser forklares til registrerede?
- **Noejagtighed**: Fejlrater, falsk positive/negative
- **Menneskelig oversight**: Hvordan overvages AI-systemet?
- **Feedback-loops**: Kan systemet forstaerke eksisterende bias over tid?
- **Dataminimering**: Bruges kun noedvendige data?
- **Revurdering**: Hvornaar og hvordan revurderes DPIA?

### Hoeringspligt (Art. 36)
Hvis DPIA viser at behandlingen indebarer hoej risiko som IKKE kan mitigeres tilstraekkeligt, SKAL den dataansvarlige konsultere Datatilsynet FOER behandling paaabegyndes.

---

## 5. Registreredes rettigheder i AI-kontekst {#rettigheder}

### Oplysningspligt (Art. 13-14)
Ved indsamling af data til AI SKAL oplyses:
- At data bruges til automatiseret behandling/profilering
- Meningsfuld information om den involverede LOGIK
- Betydningen og de forventede KONSEKVENSER for den registrerede
- **AI-specifikt**: "Meningsfuld information om logikken" kraever forklaring af AI-systemets generelle funktionsmaade, IKKE kildekoden

### Indsigtsret (Art. 15)
- Ret til at faa bekraeftelse om behandling finder sted
- Kopi af personoplysninger
- Ved automatiserede afgoerelser: meningsfuld information om logikken
- **AI-udfordring**: Komplekse modeller er svaere at forklare - men dette FRITAGER IKKE for pligten

### Ret til berigtigelse (Art. 16)
- Ret til at faa urigtige data rettet
- **AI-specifikt**: Hvad hvis forkerte data allerede har traenet en model? Potentielt krav om gen-traening

### Ret til sletning ("retten til at blive glemt") (Art. 17)
- **AI-udfordring**: Kan et individs data slettes fra en traenet model?
- **Machine unlearning**: Teknisk vanskeligt - kan kraeve gen-traening af hele modellen
- **Praktisk tilgang**: Slet kildedata + dokumenter at modellen ikke kan dekompileres til individuelle data

### Ret til indsigelse (Art. 21)
- Galder specifikt naar behandling baseres paa Art. 6(1)(e) eller (f)
- Den dataansvarlige SKAL stoppe behandling MEDMINDRE der paavises "tvingende legitime grunde"
- **AI-specifikt**: Indsigelse mod profilering til direkte markedsfoering SKAL altid respekteres (Art. 21(2))

### Ret til dataportabilitet (Art. 20)
- Data i struktureret, maskinlasbart format
- **AI-kontekst**: Galder data leveret af den registrerede, IKKE AI-genererede profiler eller inferences

---

## 6. Dataminimering og formaalsbegransning i AI {#minimering}

### Dataminimering (Art. 5(1)(c))
- Data SKAL vaere "tilstraekkelige, relevante og begransede til hvad der er noedvendigt"
- **AI-konflikt**: ML-modeller forbedres typisk med mere data - men GDPR kraever minimering
- **Loesninger**: Feature selection, aggregering, syntetiske data, federated learning, differential privacy

### Formaalsbegransning (Art. 5(1)(b))
- Data indsamlet til eet formaal maa IKKE behandles videre paa en maade der er uforenelig
- **Kompatibilitetstest (Art. 6(4))**: Forbindelsen mellem formaalene, konteksten, datatypen, konsekvenser, sikkerhedsforanstaltninger
- **Videnskabelig forskning**: Viderebehandling til videnskabelige formaal formodes at vaere foreneligt (Art. 5(1)(b) + Art. 89)

### Praktiske tilgange til dataminimering i AI
1. **Tidlig feature selection**: Identificer minimumsdata foer traening
2. **Pseudonymisering**: Erstat direkte identifikatorer (men data er stadig personoplysninger!)
3. **Anonymisering**: Hvis genuint anonymiseret falder data UDEN FOR GDPR - men fuld anonymisering er teknisk ekstremt svaert
4. **Syntetiske data**: Genererede data baseret paa statistiske moenstre - GDPR gaelder IKKE for genuint syntetiske data
5. **Federated learning**: Model traenes lokalt, kun aggregerede parametre deles
6. **Differential privacy**: Matematisk garanti for at individuelle datapunkter ikke kan identificeres

---

## 7. Traeningsdata og samtykke {#traeningsdata}

### Web scraping til AI-traening
- Offentligt tilgaengelige personoplysninger er STADIG beskyttet af GDPR
- Web scraping kraever lovligt behandlingsgrundlag
- Legitim interesse KAN vaere grundlag, men kraever grundig afvejning
- **OBS**: Flere databeskyttelsesmyndigheder har udtalt at web scraping til AI-traening er problematisk

### Tredjepartsdata
- Data kobt fra datamaeglere kraever verifikation af lovligt grundlag "hele vejen ned"
- Den dataansvarlige er ansvarlig for at sikre at kaedens lovlighed

### Samtykkehaandtering for AI
- Samtykke SKAL vaere specifikt nok til at daekke AI-traening
- "Vi bruger dine data til at forbedre vores tjenester" er IKKE specifikt nok
- **Granularitet**: Separater samtykke til kernetjeneste vs. AI-traening
- **Tilbagetrekkelse**: Skal vaere lige saa let som at give samtykke

---

## 8. International dataoverfoorsel {#overfoorsel}

### Kap. V (Art. 44-49) - Overfoorsler til tredjelande
Personoplysninger maa KUN overfoeres til lande udenfor EU/EOES naar:

1. **Adaekvansafgoerelse** (Art. 45): Kommissionen har afgjort at landet sikrer tilstraekkelig beskyttelse
2. **Passende sikkerhedsforanstaltninger** (Art. 46): Standardkontraktbestemmelser (SCC), bindende virksomhedsregler (BCR)
3. **Undtagelser** (Art. 49): Udtrykkeligt samtykke, kontraktopfyldelse, vigtige offentlige interesser

### AI-specifikke overfoorselsproblemer
- **Cloud AI-tjenester**: Hvor behandles data? AWS/Azure/GCP-regioner SKAL specificeres
- **API-kald til AI-modeller**: Naar du sender data til ChatGPT/Claude/Gemini API = potentiel tredjelandsoverfoorsel
- **Transfer Impact Assessment (TIA)**: ALTID paakreevet ved brug af SCC'er
- **Schrems II**: Supplerende foranstaltninger kan vaere noedvendige ved overfoorsel til USA
- **EU-US Data Privacy Framework**: Giver adaekvansramme for certificerede amerikanske virksomheder (VERIFICER AKTUEL STATUS)

### Praktisk for danske virksomheder der bruger AI-API'er
1. Identificer HVOR data behandles (region/land)
2. Tjek om adaekvansafgoerelse foreligger
3. Hvis ikke: implementer SCC + TIA + supplerende foranstaltninger
4. Dokumenter alt i behandlingsfortegnelsen (Art. 30)
5. Overvej EU-hostede alternativer

---

## 9. EDPB-retningslinjer om AI {#edpb}

### Vigtige EDPB-dokumenter (VERIFICER FOR NYESTE VERSIONER)
- **Retningslinjer om automatiserede afgoerelser og profilering** (WP251 rev.01)
- **Retningslinjer om samtykke** (revideret)
- **Retningslinjer om DPIA** (WP248 rev.01)
- **Retningslinjer om legitim interesse** (under revision)
- **ChatGPT Task Force rapport** (2024)
- **EDPB retningslinjer om AI og GDPR** (SOEG EFTER NYESTE VERSION)

### EDPB ChatGPT Task Force - Noeglerresultater
- OpenAI manglede tilstraekkelig transparens om traeningsdata
- Legitim interesse som behandlingsgrundlag for traening kraever grundig dokumentation
- Registreredes rettigheder (indsigt, berigtigelse, sletning) SKAL respekteres ogsaa for AI-modeller
- Web scraping til traening rejser vaesentlige GDPR-betaenkeligheder

---

## 10. Haandhaevelsessager {#haandhaevelse}

### SOEG ALTID EFTER NYESTE SAGER
Ved hvert run, soeg efter: "GDPR enforcement AI [aktuel aar]" og "Datatilsynet AI afgoerelse [aktuel aar]"

### Kendte praecedenssager (VERIFICER STATUS)
| Sag | Myndighed | Resultat | Laering |
|-----|-----------|----------|---------|
| ChatGPT/OpenAI - Italien | Garante | Midlertidigt forbud (2023), bode 15M EUR (2024) | Manglende lovligt grundlag, transparens, aldersverifikation |
| Clearview AI | Flere EU-DPA'er | Boeder i IT, FR, GR, UK (samlet >90M EUR) | Masseindsamling af ansigtsdata er ulovligt |
| Meta AI-traening | DPC Irland + flere | Under behandling | Web-data til AI-traening kraever lovligt grundlag |
| ChatGPT - Polen | UODO | Paaklage 2024 | Ret til berigtigelse i AI-kontekst |

### Typiske overtraedelser i AI-kontekst
1. Manglende lovligt behandlingsgrundlag for traeningsdata
2. Utilstraekkelig transparens om AI-brug
3. Manglende DPIA foer ibrugtagning
4. Manglende respekt for Art. 22 (automatiserede afgoerelser)
5. Utilstraekkelige svar paa indsigtsanmodninger
6. Manglende data processing agreement med AI-leverandoer
