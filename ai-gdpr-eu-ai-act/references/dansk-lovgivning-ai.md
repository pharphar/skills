# Dansk Lovgivning om AI, Databeskyttelse og GDPR

Denne reference indeholder den komplette oversigt over dansk lovgivning relevant for AI-implementering, databeskyttelse og GDPR-compliance. Alt materiale er hentet direkte fra Retsinformation API (retsinformation-api.dk).

**KRITISK: DYNAMISK OPSLAG OBLIGATORISK** - Denne fil er en NAVIGATIONSGUIDE, IKKE en lovkilde.
Du SKAL for HVERT run:
1. **HENTE AKTUEL lovtekst** via Retsinformation API: `GET /v1/lovgivning/{aar}/{nummer}/versions/latest/markdown`
2. **SOEGE efter NYE love**: `GET /v1/lovgivning/?search=kunstig+intelligens&limit=20` og `?search=databeskyttelse&limit=20`
3. **SOEGE paa web**: "Datatilsynet AI [aktuel aar]" + "Digitaliseringsstyrelsen AI [aktuel aar]" + "ny dansk AI-lovgivning [aktuel aar]"
4. **TJEKKE for nye BEK'er**: Der kan vaere udstedt nye bekendtgoerelser om AI-behandling af persondata
5. **ALDRIG citere tekst fra denne fil som lovtekst** - HENT den ALTID dynamisk fra API'et

Alt indhold nedenfor er BASELINE-KONTEKST fra research-tidspunktet. VERIFICER ALTID mod aktuel API-data.

---

## Indholdsfortegnelse
1. [Databeskyttelsesloven (LBK 289/2024)](#databeskyttelsesloven)
2. [Lov om supplerende bestemmelser til AI-forordningen (LOV 467/2025)](#ai-forordningsloven)
3. [BEK om statens AI-behandling af personoplysninger (BEK 100/2026)](#bek-100-2026)
4. [BEK om kommunernes AI-behandling (BEK 101/2026)](#bek-101-2026)
5. [BEK om Uddannelsesstyrelsens AI-brug (BEK 813/2025)](#bek-813-2025)
6. [BEK om Arbejdstilsynets AI-brug (BEK 868/2025)](#bek-868-2025)
7. [Retsinformation API-opslagsguide](#api-guide)

---

## 1. Databeskyttelsesloven (LBK 289/2024) {#databeskyttelsesloven}

**Fuld titel**: Bekendtgoerelse af lov om supplerende bestemmelser til forordning om beskyttelse af fysiske personer i forbindelse med behandling af personoplysninger og om fri udveksling af saadanne oplysninger (databeskyttelsesloven)
**Konsolideret version**: LBK nr 289 af 8. marts 2024
**Retsinformation**: https://www.retsinformation.dk/eli/lta/2024/289
**API-endpoint**: `GET /v1/lovgivning/2024/289/versions/latest/markdown`

### Kerneparagraffer med AI-relevans

#### Kap. 1: Lovens formaal og anvendelsesomraade (SS 1-4)
- **SS 1**: Loven supplerer og implementerer EU-forordning 2016/679 (GDPR). Gaelder for automatiseret behandling af personoplysninger og manuel behandling i registre.
- **SS 2**: Udvider anvendelsesomraadet til ogsaa at daekke: manuelle dataoverfoersler mellem offentlige myndigheder, virksomhedsoplysninger hos kreditbureauer, al tv-overvaagning, og beskyttelse af afdoede personers data i 10 aar efter doeden.
- **SS 3**: Undtagelser: menneskerettighedskonventioner, politi/forsvarsefterretning, parlamentarisk arbejde, mediedatabaser, journalistisk behandling.
- **SS 4**: Geografisk: Gaelder for behandling foretaget af enheder etableret i Danmark uanset behandlingssted. Gaelder for ikke-EU enheder der tilbyder varer/tjenester til danske borgere eller overvaager deres adfaerd.

#### Kap. 2-3: Behandlingskrav (SS 5-15)
- **SS 5-8**: Data skal indsamles til udtrykkelige, legitime formaal. Folsomme data kraever specifikt lovligt grundlag. Offentlige organers haandtering af straffeoplysninger begreanses til noedvendige operationelle formaal.
- **SS 9-11**: Juridiske informationssystemer og videnskabelig forskning kan behandle folsomme data under specifikke betingelser. Personnumre kraever begraenset haandtering.
- **SS 12-15**: Ansaettelsesrelateret behandling skal overholde arbejdsretskrav.

#### Kap. 5: Registreredes rettigheder og begraensninger (SS 22-23)
- **SS 22**: Registreredes rettigheder (indsigt, sletning, indsigelse) KAN begraenses naar private interesser vaesentligt overstiger den registreredes, eller ved "overordnede offentlige interesser" inkl. statssikkerhed, forsvar, rethaandhaevelse.
- **SS 23**: Offentlige myndigheder behover ikke informere registrerede ved genanvendelse af data til andre formaal baseret paa lovhjelmel - UNDTAGEN ved datamatchning til kontrolformaal.

#### Kap. 6: DPO og tilsyn (SS 24-38)
- **SS 24**: DPO-fortrolighed - databeskyttelsesraadgivere maa ikke ulovligt videregive oplysninger.
- **SS 27**: Datatilsynet bestaar af et raad og sekretariat, fungerer uafhaengigt under GDPR Kap. VI-VII.
- **SS 28**: Regeringen SKAL hoere Datatilsynet ved lovgivning der paavirker privatlivsbeskyttelse.
- **SS 29**: Datatilsynet kan kraeve enhver relevant information og har uhindret adgang til alle behandlingssteder UDEN retskendelse.
- **SS 30**: Datatilsynets afgoerelser kan IKKE administrativt paaklages.
- **SS 31**: Datatilsynet kan forbyde, begraense eller suspendere overfoersler af folsomme data til tredjelande.

#### Kap. 7: Sanktioner (SS 39-43)
- **SS 41**: Overtraedelser af GDPR-forpligtelser, grundlaeggende principper, registreredes rettigheder og tredjelandsoverfoersler medforer BODER eller op til 6 MAANEDERS FAENGSEL. Fortabelse af behandlingsrettigheder muligt. 5-aarig foraeldelsesfrist.
- **SS 42**: Datatilsynet kan tilbyde UDENRETLIGT FORLIG for mindre overtraedelser.
- **SS 43**: Retten kan FORBYDE operatorer/databehandlere at fortsaette arbejde ved kriminel adfaerd.

---

## 2. Lov om supplerende bestemmelser til AI-forordningen (LOV 467/2025) {#ai-forordningsloven}

**Fuld titel**: Lov om supplerende bestemmelser til forordningen om kunstig intelligens
**Lownummer**: LOV nr 467 af 14. maj 2025
**Ikrafttraedelse**: 2. august 2025
**Retsinformation**: https://www.retsinformation.dk/eli/lta/2025/467
**API-endpoint**: `GET /v1/lovgivning/2025/467/versions/latest/markdown`
**EU-forordning**: Forordning (EU) 2024/1689 om harmoniserede regler for kunstig intelligens

### Kap. 1: Anvendelsesomraade
Loven anvender EU AI-forordning 2024/1689 inden for Danmarks jurisdiktion.

### Kap. 2: Nationale kompetente myndigheder
Tre myndigheder udpeges:
1. **Digitaliseringsstyrelsen** - primaer tilsynsmyndighed og markedsovervaagningsorgan
2. **Datatilsynet** - databeskyttelsestilsyn i AI-kontekst
3. **Domstolsstyrelsen** - retssystemets tilsyn

**Befoejelser tildelt myndighederne**:
- Kraeve information fra omfattede enheder
- Adgang til forretningslokaler UDEN retskendelse (med korrekt legitimation)
- Foretage tekniske undersoegelser af AI-systemer paa stedet
- Udstede paabud om compliance og midlertidige forbud
- Offentliggoere afgoerelser om forbudte AI-praksisser

### Kap. 3: Sanktioner
- Overtraedelse af forbudte AI-praksisser medforer BODER
- Afgivelse af falske eller vildledende oplysninger medforer BODER
- Hindring af myndighedsadgang/-inspektion medforer BODER
- Manglende overholdelse af paabud medforer BODER
- **5 aars foraaldelsesfrist**
- Virksomheder haefter efter straffelovens kapitel 5 (selskabers strafansvar)

### Kap. 4: Ikrafttraedelse
2. august 2025

### Kap. 5: Territorial anvendelse
Undtager Faeroeerne og Groenland.

---

## 3. BEK om statens AI-behandling af personoplysninger (BEK 100/2026) {#bek-100-2026}

**Fuld titel**: Bekendtgoerelse om Styrelsen for Arbejdsmarked og Rekrutterings behandling af personoplysninger med kunstig intelligens
**BEK nr**: 100 af 20. januar 2026
**Ikrafttraedelse**: 1. februar 2026
**API-endpoint**: `GET /v1/lovgivning/2026/100/versions/latest/markdown`

### Kernebestemmelser
- Styrelsen maa anvende AI og lignende digitale loesninger til "sammenstilling og anden behandling af personoplysninger"
- Omfatter udvikling af IT-systemer, traeningsdata og moenstergenkendelse
- **Tilladte datakategorier**: Identifikation, kontaktinfo, CPR-numre, helbredsoplysninger, civilstand, bopael, CV, arbejdshistorik, kompetencer, brugeradfaerdslogge
- **Dataansvar**: Styrelsen er dataansvarlig for al AI-behandling
- **Genbrug af data**: Indsamlede data maa genanvendes til nye AI-formaal med fuld databeskyttelsescompliance
- **Transparenskrav**: Styrelsen SKAL offentligt oplyse om AI-anvendelse
- **Syntetiske data**: Tilladelse til at skabe kunstige datasaet til test og deling med institutioner/forskere
- **Sikkerhedskrav**: Passende tekniske og organisatoriske foranstaltninger, inkl. kryptering og adgangskontroller

---

## 4. BEK om kommunernes AI-behandling (BEK 101/2026) {#bek-101-2026}

**Fuld titel**: Bekendtgoerelse om kommunernes behandling af personoplysninger med kunstig intelligens
**BEK nr**: 101 af 20. januar 2026
**Ikrafttraedelse**: 1. februar 2026
**API-endpoint**: `GET /v1/lovgivning/2026/101/versions/latest/markdown`

### Kernebestemmelser
**Tilladte AI-anvendelser (SS 1)**:
- Datamatchning og informationshaandtering
- Moenstergenkendelse og profileringsaktiviteter
- Systemudvikling, implementering og drift
- Metode- og modeludvikling gennem traening
- Genbrug af data til nye AI-formaal

**KRITISK BEGR'NSNING**: Kommuner KAN IKKE traeffe afgoerelser "baseret paa automatisk behandling, herunder profilering" - dvs. fuldautomatiserede afgoerelser er FORBUDT for kommuner.

**Kreavede sikkerhedsforanstaltninger (SS 2)**:
- Dokumentation af AL AI-systembrug, inkl. teknologianvendelse og datakilder
- GDPR-overholdelse, specifikt adgangskontroller og kryptering jf. Artikel 5(1)(f)
- Passende tekniske og organisatoriske sikkerhedsforanstaltninger
- Privacy-by-design tilgange
- Databehandlere skal opfylde identiske krav
- Transparens naar persondata behandles med AI

**Tilsyn**: Styrelsen for Arbejdsmarked og Rekruttering

---

## 5. BEK om Uddannelsesstyrelsens AI-brug (BEK 813/2025) {#bek-813-2025}

**BEK nr**: 813 af 21. juni 2025
**Ikrafttraedelse**: 1. juli 2025
**API-endpoint**: `GET /v1/lovgivning/2025/813/versions/latest/markdown`

### Kernebestemmelser
- Uddannelses- og Forskningsstyrelsen maa bruge AI til behandling af personoplysninger i SU-ansoegninger
- **9 tilladte datakategorier**: Identifikation, kontakt, CPR, uddannelseshistorik, helbredsoplysninger, beskaeftigelses-/indkomstdata, familierelationer, statsborgerskab, tidligere SU, private/sociale/strafbare forhold
- **Transparenskrav**: Offentliggoerelse paa www.su.dk om AI-anvendelse
- **Sikkerhed**: GDPR-standarder, risikovurderinger, accountability-dokumentation, periodiske reviews

---

## 6. BEK om Arbejdstilsynets AI-brug (BEK 868/2025) {#bek-868-2025}

**BEK nr**: 868 af 23. juni 2025
**Ikrafttraedelse**: 1. juli 2025
**API-endpoint**: `GET /v1/lovgivning/2025/868/versions/latest/markdown`

### Kernebestemmelser
- Arbejdstilsynet maa foretage "datamatchning og anden behandling af personoplysninger i AI-loesninger"
- **16 tilladte datakategorier** inkl. saerligt folsomme: racemessig/etnisk oprindelse, religioes overbevisning, seksuel orientering, straffehistorik, politiske holdninger, filosofiske overbevisninger, fagforeningsmedlemskab
- **Konsekvensanalyse OBLIGATORISK** foer implementering af hver AI-behandlingsaktivitet
- Skriftlige interne retningslinjer for medarbejderadgang og datamatchningsautorisering
- Regelmaessige reviews af opbevaringsnoedvendighed
- Sletningsfrister fastsaettes under konsekvensanalysen

---

## 7. Retsinformation API-opslagsguide {#api-guide}

Brug disse API-kald til at verificere og hente aktuel lovgivning:

### Soeg efter AI-love
```
GET https://retsinformation-api.dk/v1/lovgivning/?search=kunstig+intelligens&limit=20
```

### Soeg efter databeskyttelseslove
```
GET https://retsinformation-api.dk/v1/lovgivning/?search=databeskyttelse&limit=20
```

### Hent specifik lov som markdown
```
GET https://retsinformation-api.dk/v1/lovgivning/{aar}/{nummer}/versions/latest/markdown
```

### Hent specifik paragraf
```
GET https://retsinformation-api.dk/v1/lovgivning/{aar}/{nummer}/paragraphs/{paragraf}
```

### Hent historisk version pr. dato
```
GET https://retsinformation-api.dk/v1/lovgivning/{aar}/{nummer}/versions/at/{YYYY-MM-DD}/markdown
```

### Hent aendringer
```
GET https://retsinformation-api.dk/v1/lovgivning/{aar}/{nummer}/amendments
```

### Vigtige lovnumre til hurtig opslag
| Lov | Aar/Nummer | Beskrivelse |
|-----|-----------|-------------|
| Databeskyttelsesloven | 2024/289 | Konsolideret GDPR-supplement |
| AI-forordningsloven | 2025/467 | Danmarks AI Act-supplement |
| BEK statens AI | 2026/100 | Statens AI-persondata |
| BEK kommuners AI | 2026/101 | Kommunernes AI-persondata |
| BEK uddannelses-AI | 2025/813 | Uddannelsesstyrelsens AI |
| BEK arbejdstilsyns-AI | 2025/868 | Arbejdstilsynets AI |

### Rate limits
- 20 requests/time, 50 requests/dag per IP
- Prioriter de mest relevante kald
- Brug altid `limit` parameteren
