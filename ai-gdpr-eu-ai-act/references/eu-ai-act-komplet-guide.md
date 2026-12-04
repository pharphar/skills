# EU AI Act - Komplet Reference (Forordning 2024/1689)

**KRITISK: DYNAMISK OPSLAG OBLIGATORISK** - Denne fil er en NAVIGATIONSGUIDE, IKKE en lovkilde.
Du SKAL for HVERT run:
1. **HENTE den faktiske EU AI Act-tekst** via WebSearch ("EU AI Act Article [X] full text site:eur-lex.europa.eu [aktuel aar]") eller WebFetch paa eur-lex.europa.eu
2. **SOEGE efter updates**: "EU AI Act [emne] [aktuel maaned] [aktuel aar]" + "Digital Omnibus AI [aktuel aar] status"
3. **VERIFICERE alle datoer** mod dags dato - deadlines kan vaere aendret af Digital Omnibus
4. **ALDRIG citere tekst fra denne fil som lovtekst** - brug den KUN til at vide HVAD du skal slaa op
5. **TJEKKE haandhaevelsessager**: "EU AI Act enforcement [aktuel aar]" for ny praecedens

Alt indhold nedenfor er BASELINE-KONTEKST der kan vaere foraeldet. VERIFICER ALTID.

---

## Indholdsfortegnelse
1. [Oversigt og tidslinje](#oversigt)
2. [Risikokategorier](#risiko)
3. [Forbudte AI-praksisser (Art. 5)](#forbudt)
4. [Hoejrisiko AI-systemer (Art. 6-49)](#hoejrisiko)
5. [Generel AI / GPAI (Art. 51-56)](#gpai)
6. [Transparenskrav (Art. 50)](#transparens)
7. [Sanktioner (Art. 99-101)](#sanktioner)
8. [Governance og tilsyn (Art. 64-74)](#governance)
9. [Regulatoriske sandkasser (Art. 57-58)](#sandkasser)
10. [Grundlaeggende rettigheder (Art. 27)](#rettigheder)
11. [Implementeringstidslinje](#tidslinje)

---

## 1. Oversigt og tidslinje {#oversigt}

EU AI Act (Forordning (EU) 2024/1689) blev vedtaget den 13. juni 2024 og offentliggjort i EU-Tidende den 12. juli 2024. Det er verdens foerste omfattende AI-lovgivning.

### Implementeringstidslinje (VERIFICER MOD AKTUEL DATO)
| Dato | Hvad traeder i kraft |
|------|---------------------|
| **2. feb 2025** | Forbud mod visse AI-praksisser (Art. 5) + AI-literacy krav (Art. 4) |
| **2. aug 2025** | GPAI-krav (Art. 51-56) + governance-struktur + sanktioner |
| **2. aug 2026** | HOVEDPARTEN: hoejrisiko-krav, transparenskrav, compliance for de fleste systemer |
| **2. aug 2027** | Visse hoejrisiko AI i bilag I (regulerede produkter) |

---

## 2. Risikokategorier {#risiko}

EU AI Act indforer et RISIKOBASERET SYSTEM med fire niveauer:

### Uacceptabel risiko (FORBUDT - Art. 5)
AI-systemer der udgoer en klar trussel mod grundlaeggende rettigheder. Disse er FORBUDT.

### Hoej risiko (STRENGE KRAV - Art. 6-49)
AI-systemer der kan paavirke sundhed, sikkerhed eller grundlaeggende rettigheder vaesentligt. Skal opfylde strenge krav foer markedsforing.

### Begraenset risiko (TRANSPARENSKRAV - Art. 50)
AI-systemer med specifikke transparensforpligtelser overfor brugerne.

### Minimal/ingen risiko
De fleste AI-systemer. Ingen specifikke krav ud over generel lovgivning. Frivillige adfaerdskodekser opfordres.

---

## 3. Forbudte AI-praksisser (Art. 5) {#forbudt}

**I KRAFT SIDEN 2. FEBRUAR 2025**

Foelgende AI-praksisser er FORBUDT i EU:

### Art. 5(1)(a) - Subliminal manipulation
AI-systemer der anvender subliminale teknikker ud over en persons bevidsthed, eller bevidst manipulerende/vildledende teknikker, med det formaal eller den virkning vaesentligt at forvrenge adfaerd og foraarsage skade.

### Art. 5(1)(b) - Udnyttelse af saarbarhed
AI-systemer der udnytter saarbarhed hos specifikke grupper (alder, handicap, social/oekonomisk situation) med formaal at forvringe adfaerd paa en maade der foraarsager skade.

### Art. 5(1)(c) - Social scoring
AI-systemer brugt af offentlige myndigheder (eller paa deres vegne) til social scoring - dvs. evaluering/klassificering af personer baseret paa social adfaerd eller personlighedstraek, naar scoren foerer til skadelig eller ugunstig behandling i kontekster der er uforholdsmaessige eller urelaterede.

### Art. 5(1)(d) - Kriminalitetsforudsigelse
AI-systemer der foretager risikovurderinger af fysiske personer for at vurdere risikoen for at begaa strafbare handlinger, UDELUKKENDE baseret paa profilering eller personlighedstraek. Undtagelse: systemer der stoetter menneskelig vurdering baseret paa objektive, verificerbare fakta.

### Art. 5(1)(e) - Masseindsamling af ansigtsbilleder
AI-systemer der skaber eller udvider ansigtsgenkendelsesdatabaser gennem ikke-maalrettet indsamling (scraping) af ansigtsbilleder fra internettet eller CCTV-optagelser.

### Art. 5(1)(f) - Emotionsgenkendelse paa arbejdspladser/i uddannelse
AI-systemer der udleder emotioner paa arbejdspladser og i uddannelsesinstitutioner. Undtagelse: systemer installeret af medicinske/sikkerhedsmaessige aarsager.

### Art. 5(1)(g) - Biometrisk kategorisering af folsomme data
AI-systemer der kategoriserer personer baseret paa biometriske data for at udlede race, politiske holdninger, fagforeningsmedlemskab, religioes overbevisning, sexliv eller seksuel orientering. Undtagelse: etikettering/filtrering af lovligt erhvervede biometriske datasaet ved rethaandhaevelse.

### Art. 5(1)(h) - Real-time biometrisk fjernidentifikation (RBI) i det offentlige rum
Brug af real-time biometriske fjernidentifikationssystemer i offentligt tilgaengelige rum til rethaandhaevelse. Snaevere undtagelser for: (i) maalrettet soegning efter savnede personer/ofre, (ii) forhindring af konkrete trusler mod liv/terrorangreb, (iii) identifikation af mistankte for specifikke alvorlige strafbare handlinger.

---

## 4. Hoejrisiko AI-systemer (Art. 6-49) {#hoejrisiko}

### Hvornaar er et AI-system hoejrisiko? (Art. 6)

**Kategori 1 - Bilag I (sikkerhedsprodukter)**:
AI-systemer der er sikkerhedskomponenter i produkter eller selv er produkter daekket af EU-harmoniseringslovgivning listet i bilag I (f.eks. maskindirektivet, medicinsk udstyr, legetoj, elevatorer, radioudstyr mv.)

**Kategori 2 - Bilag III (stand-alone systemer)**:
AI-systemer i foelgende omraader:

| # | Omraade | Eksempler |
|---|---------|-----------|
| 1 | **Biometri** | Fjernbiometrisk identifikation (ikke real-time), emotionsgenkendelse, biometrisk kategorisering |
| 2 | **Kritisk infrastruktur** | Styring af digital infrastruktur, vej/vand/gas/varme/el-forsyning |
| 3 | **Uddannelse og erhvervsuddannelse** | Adgangsbestemmelse, evaluering af laeringsresultater, tilsyn ved eksaminer, vurdering af passende uddannelsesniveau |
| 4 | **Beskaeftigelse og personaleledelse** | Rekruttering, screening, filtrering af ansoegninger, evalueringer paa arbejdspladsen, forfremmelse/afskedigelse, opgavefordeling baseret paa adfaerd/personlighed |
| 5 | **Adgang til vaesentlige tjenester** | Kreditvaerdighed, forsikringspraemier, sociale ydelser, livs-/sundhedsforsikring, noedsituation-dispatching |
| 6 | **Rethaandhaevelse** | Risikovurdering for ofre, loegnedetektorer, bevisevaluering, kriminalitetsforudsigelse (med menneskelig oversight) |
| 7 | **Migration, asyl og graensekontrol** | Risikovurdering, verifikation af rejsedokumenter, asylbehandling |
| 8 | **Retspleje og demokratiske processer** | Juridisk research, lovfortolkning, alternativ konfliktloesning, valgpaavirkningssystemer |

### Krav til hoejrisiko AI-systemer

Foelgende krav SKAL opfyldes (i kraft fra 2. aug 2026):

#### Art. 9 - Risikostyringssystem
- Etablere, implementere, dokumentere og vedligeholde et risikostyringssystem
- Identificere og analysere kendte og forudsigelige risici
- Estimere og evaluere risici ved tilsigtet brug OG forudsigelig misbrug
- Vedtage passende risikostyringsforanstaltninger
- Teste for at sikre konsistente forventede resultater

#### Art. 10 - Data og datastyring
- Traenings-, validerings- og testdata SKAL opfylde kvalitetskriterier
- Datastyringspraksis vedr. designvalg, dataindsamling, forberedelse, relevans, repraesentativitet, fejlfrihed og komplethed
- Bias-detektion og -korrektion
- Saerlig opmaarksomhed paa geografisk, kontekstuel og adfaerdsmaessig repraesentativitet

#### Art. 11 - Teknisk dokumentation
- Udarbejdes FOER markedsforing
- Holdes opdateret
- Demonstrere compliance med alle krav
- Minimum: systembeskrivelse, design, udvikling, test, validering, overvaaagning

#### Art. 12 - Logfoering (record-keeping)
- Automatisk logning af haendelser gennem AI-systemets levetid
- Sporbarhed af systemets funktion
- Logge skal muliggoere overvaaagning efter markedsforing

#### Art. 13 - Transparens og information til brugere
- Brugsanvisning med klar, forstaelelig information
- Udbyderens identitet og kontaktoplysninger
- AI-systemets karakteristika, kapabiliteter og begraensninger
- Ydeevnemaaltall inkl. noejagtighed, robusthed og cybersikkerhed
- Kendte/forudsigelige omstaendigheder der kan pavirke ydeevne
- Menneskelig oversight-specifikation
- Forventet levetid og vedligeholdelsesbehov

#### Art. 14 - Menneskelig oversight
- AI-systemer SKAL designes saa mennesker effektivt kan overvage dem
- Mulighed for at forstaa systemets kapabiliteter og begraensninger
- Evne til korrekt at fortolke output
- Mulighed for at beslutte IKKE at anvende systemet eller tilsidesaette output
- Mulighed for at afbryde systemet via "stop"-knap eller lignende

#### Art. 15 - Noejagtighed, robusthed og cybersikkerhed
- Passende noejagtighed som deklareret
- Modstandsdygtighed over for fejl og uoverensstemmelser
- Cybersikkerhedsforanstaltninger mod uautoriseret adgang og manipulation

#### Art. 16-29 - Forpligtelser for udbyere, importoerer, distributorer, brugere
- **Udbydere (Art. 16)**: Sikre compliance, kvalitetsstyring, teknisk dokumentation, CE-maerkning, post-market overvaaagning
- **Importoerer (Art. 23)**: Verificere udbyders compliance foer import
- **Distributorer (Art. 24)**: Verificere CE-maerkning og dokumentation
- **Brugere/ibrugtagere (Art. 26)**: Anvende iht. brugsanvisning, overvage drift, rapportere alvorlige haendelser, foretage FRIA (fundamental rights impact assessment) for offentlige organer

---

## 5. General Purpose AI / GPAI (Art. 51-56) {#gpai}

**I KRAFT SIDEN 2. AUGUST 2025**

### Art. 51-52 - GPAI-modeller (ALLE)
Alle udbydere af GPAI-modeller SKAL:
- Udarbejde og vedligeholde teknisk dokumentation (inkl. traening og test, evaluering)
- Stille information og dokumentation til raadighed for downstream-udbydere
- Etablere en politik for overholdelse af EU-ophavsretlovgivning
- Offentliggoere en tilstraekkelig detaljeret sammenfattelse af traeningsdata (iht. AI Office-skabelon)

### Art. 51(2) - GPAI med systemisk risiko
Ud over ovenstaaende SKAL udbydere af GPAI-modeller med systemisk risiko OGSAA:
- Foretage modelvaluering iht. standardiserede protokoller og vaertojer
- Vurdere og afboede mulige systemiske risici paa EU-niveau
- Spoere, dokumentere og rapportere alvorlige haendelser til AI Office og nationale myndigheder
- Sikre passende cybersikkerhedsbeskyttelse

### Hvornaar har en GPAI systemisk risiko?
- Kumulativ beregningsmangde > 10^25 FLOP brugt til traening, ELLER
- Kommissionen klassificerer den som saadan baseret paa kapabiliteter, raekkevidde, udbredelse mv.

### Adfaerdskodekser (Art. 56)
AI Office faciliterer udarbejdelse af adfaerdskodekser (codes of practice) for GPAI-udbydere. Disse kodekser er frivillige men kan bruges til at demonstrere compliance.

---

## 6. Transparenskrav (Art. 50) {#transparens}

**I KRAFT FRA 2. AUGUST 2026**

### Art. 50(1) - AI-systemer der interagerer med mennesker
Udbydere SKAL sikre at systemet informerer personen om at de interagerer med et AI-system - MEDMINDRE det er indlysende for en rimelig informeret person.

### Art. 50(2) - Emotionsgenkendelse/biometrisk kategorisering
Udbydere SKAL informere de udsatte personer om systemets funktion og behandle personoplysninger iht. GDPR, LED og forordning 2018/1725.

### Art. 50(3) - Deepfakes/syntetisk indhold
Udbydere af AI-systemer der genererer syntetisk lyd-, billed-, video- eller tekstindhold SKAL sikre at output er maskinlaesbart maerket som kunstigt genereret eller manipuleret. Teknisk implementering iht. standarder.

### Art. 50(4) - AI-genereret tekst om offentlige anliggender
Naar AI genererer eller manipulerer tekst der offentliggoeres med det formaal at informere offentligheden om offentlige anliggender, SKAL dette oplyses - medmindre indholdet gennemgaar menneskelig redaktionel kontrol.

---

## 7. Sanktioner (Art. 99-101) {#sanktioner}

### Boedestoerrelser
| Overtraedelse | Maks. bode | Maks. for SMV/startup |
|--------------|-----------|----------------------|
| Forbudte AI-praksisser (Art. 5) | **35 mio. EUR** eller **7% af global aarsomsaetning** | Proportionalt lavere |
| Hoejrisiko krav-overtraedelser | **15 mio. EUR** eller **3% af global aarsomsaetning** | Proportionalt lavere |
| Afgivelse af forkerte oplysninger | **7,5 mio. EUR** eller **1% af global aarsomsaetning** | Proportionalt lavere |

### Hensyn ved boedefastsaettelse
- Overtraedelsens art, alvor og varighed
- Antal beroorte personer og skadens omfang
- Forsaetlighed eller uagtsomhed
- Foranstaltninger truffet for at afboede skade
- Grad af samarbejde med myndigheder
- Tidligere overtraedelser
- Virksomhedens stoerrelse og markedsandel

### SMV-beskyttelse
Art. 99(6): Naar boeder paalaegges SMV'er inkl. startups, skal dette vaere effektivt, proportionalt og afskraekkende, men ogsaa tage hensyn til oekonomisk levedygtighed.

---

## 8. Governance og tilsyn (Art. 64-74) {#governance}

### EU-niveau
- **AI Office** (under EU-Kommissionen): Tilsyn med GPAI-modeller, koordinering af haaandhaevelse, udstedelse af vejledninger
- **European Artificial Intelligence Board**: Raadgivende organ med repraesentanter fra alle medlemsstater
- **Videnskabeligt panel**: Uafhaengige eksperter der raadgiver AI Office

### Nationalt niveau (Danmark)
Jf. LOV 467/2025:
- **Digitaliseringsstyrelsen**: Primaer national kompetent myndighed og markedsovervaagningsorgan
- **Datatilsynet**: Databeskyttelsestilsyn i AI-kontekst
- **Domstolsstyrelsen**: Retssystemets tilsyn

---

## 9. Regulatoriske sandkasser (Art. 57-58) {#sandkasser}

Medlemsstater SKAL etablere mindst en AI-regulatorisk sandkasse paa nationalt niveau senest 2. august 2026.

### Formaal
- Muliggoere kontrolleret udvikling, test og validering af innovative AI-systemer
- Foer eller efter markedsforing, under direkte tilsyn af kompetente myndigheder
- Fremme AI-innovation inden for lovgivningsrammerne
- Prioriteret adgang for SMV'er og startups

### Rammer
- Aftalt plan med deltageren
- Specifikke betingelser og beskyttelsesforanstaltninger
- Afgraenset tidsperiode
- Mulighed for at udvide under visse omstaendigheder

---

## 10. Grundlaeggende rettigheder (Art. 27) {#rettigheder}

### Fundamental Rights Impact Assessment (FRIA)
Brugere af hoejrisiko AI-systemer der er **offentlige organer** eller **private enheder der leverer offentlige tjenester** SKAL foretage en vurdering af konsekvenserne for grundlaeggende rettigheder FOER ibrugtagning.

FRIA skal indeholde:
- Beskrivelse af de processer hvori AI-systemet anvendes
- Tidsperiode og frekvens for brug
- Kategorier af beroorte personer
- Specifikke risici for beroorte gruppers rettigheder
- Beskrivelse af menneskelig oversight
- Foranstaltninger ved materialisering af risici
- Notificering til Datatilsynet (som markedsovervaagningsmyndighed)

---

## 11. Detaljeret implementeringstidslinje {#tidslinje}

| Dato | Bestemmelse | Artikler |
|------|------------|----------|
| 1. aug 2024 | Forordningen traeder i kraft | - |
| **2. feb 2025** | Forbudte praksisser + AI-literacy | Art. 5, Art. 4 |
| **2. aug 2025** | GPAI-krav + governance + sanktioner + fortrolighed | Art. 51-56, Kap. VII-XII, Art. 78 |
| **2. feb 2026** | Medlemsstater udpeger kompetente myndigheder | Art. 70 |
| **2. aug 2026** | ALLE oevrige bestemmelser inkl. hoejrisiko | Art. 6-49, Art. 50, Art. 57-58 |
| **2. aug 2027** | Hoejrisiko AI i bilag I-produkter | Art. 6(1) |

### Overgangsbestemmelser
- AI-systemer allerede paa markedet foer ikrafttraedelse: 36 maaneders overgangsperiode
- GPAI-modeller paa markedet foer 2. aug 2025: 12 maaneders overgang (til 2. aug 2026)
- Hoejrisiko AI brugt af offentlige myndigheder: Maks. overgang til 2. aug 2030 for eksisterende systemer
