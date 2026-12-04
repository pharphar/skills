# Praktiske Compliance-Tjeklister og Skabeloner

**VIGTIG INSTRUKTION**: Denne fil indeholder praktiske tjeklister. Ved HVERT run SKAL du:
1. Verificere at alle deadlines er aktuelle (tjek mod dagens dato)
2. Soege efter "EU AI Act compliance checklist [aktuel dato]" for opdateringer
3. Tjekke Digital Omnibus-status (potentiel udskydelse af deadlines)

---

## Indholdsfortegnelse
1. [Master-compliance-tjekliste (tidslinje)](#master)
2. [AI-systemregister skabelon](#register)
3. [DPIA for AI - trin-for-trin](#dpia)
4. [Fundamental Rights Impact Assessment (FRIA)](#fria)
5. [AI Acceptable Use Policy skabelon](#policy)
6. [AI-leverandoer due diligence](#vendor)
7. [Incident response for AI](#incident)
8. [Specifik AI-vaerktojscompliance](#tools)
9. [Danske ressourcer og skabeloner](#danske)

---

## 1. Master-compliance-tjekliste {#master}

### ALLEREDE GAELDENDE (siden 2. feb 2025)
- [ ] Verificer at INGEN AI-systemer i brug falder under de 8 forbudte kategorier (Art. 5)
- [ ] Implementer AI-literacy program for ALLE medarbejdere der arbejder med AI (Art. 4)
- [ ] Dokumenter AI-literacy-programmet (tilpasset roller og kontekst)

### INDEN 2. AUGUST 2026 (VERIFICER AKTUEL DATO - tjek Digital Omnibus-status)
- [ ] **Klassificer ALLE AI-systemer** efter risikoniveau (forbudt/hoej/begraenset/minimal)
- [ ] **Opret AI-systemregister** med alle AI-systemer i organisationen
- [ ] For **hoejrisiko-systemer**: Implementer fuld compliance-pakke
  - [ ] Risikostyringssystem (Art. 9)
  - [ ] Datastyring og kvalitetskrav (Art. 10)
  - [ ] Teknisk dokumentation (Art. 11 + Bilag IV)
  - [ ] Logfoering og sporbarhed (Art. 12)
  - [ ] Transparens og brugerinformation (Art. 13)
  - [ ] Menneskelig oversight (Art. 14)
  - [ ] Noejagtighed, robusthed, cybersikkerhed (Art. 15)
  - [ ] Overensstemmelsesundersoegelse (Art. 43)
  - [ ] CE-maerkning (Art. 48)
  - [ ] Registrering i EU-database (Art. 49)
- [ ] For **begraenset risiko**: Implementer transparensforpligtelser
  - [ ] Chatbot-disclosure (brugere skal vide de taler med AI)
  - [ ] Deepfake/AI-indhold maerkning
- [ ] Gennemfoer/opdater **DPIA** for alle AI-systemer med persondata
- [ ] Gennemfoer **FRIA** for offentlige myndigheder og leverandoerer af offentlige tjenester
- [ ] Sikre **granulart samtykke** hvor samtykke er behandlingsgrundlag
- [ ] Implementer **human-in-the-loop** for vaesentlige afgoerelser
- [ ] Gennemgaa **medarbejderovervagning** med AI - dokumenter noedvendighed og proportionalitet
- [ ] Gennemgaa **AI-genereret markedsfoeringsindhold** maerkningsprocesser
- [ ] Sikre dataetik-redegoerelse i aarsregnskab (aarsregnskabsloven SS 99d)

### ANBEFALEDE TILTAG
- [ ] Ansoeg om **regulatorisk sandkasse** (tjek aktuelle frister paa datatilsynet.dk)
- [ ] Overvej **D-maerket certificering** som tillidsignal
- [ ] Overvag Datatilsynets haandhaevelsesprioriteter
- [ ] Forbered produktansvarsopdateringer (revideret EU-produktansvarsdirektiv)

### NOEGLEPERSONER OG KONTAKTER (DK)
- Digitaliseringsstyrelsen (AI Act): **AIA@digst.dk**
- Datatilsynet (GDPR/data): **dt@datatilsynet.dk**
- Sandkasse-ansoegninger: **sandkasse@datatilsynet.dk** og **sandkasse@digst.dk**

---

## 2. AI-systemregister skabelon {#register}

Foer ibrugtagning af ethvert hoejrisiko AI-system SKAL udbydere registrere i EU-databasen. Internt boer organisationer ogsaa foere et register.

### Register-felter (minimum)
| Felt | Beskrivelse | Eksempel |
|------|------------|---------|
| System-ID | Unikt ID | AI-2024-001 |
| Systemnavn | Handelsnavn | SmartHire Pro |
| Udbyder | Leverandoer/udvikler | VendorCo ApS |
| Formaal | Tilsigtet anvendelse | CV-screening til rekruttering |
| AI-type | ML, deep learning, NLP, etc. | Transformer-baseret NLP |
| Risikokategori | Forbudt/hoej/begraenset/minimal | Hoejrisiko (Bilag III, pkt. 4) |
| Rolle | Udbyder/ibrugtager/begge | Ibrugtager |
| Persondata | Ja/nej + kategorier | Ja - navn, CV, kompetencer |
| Folsomme data | Art. 9/10 data? | Nej |
| Behandlingsgrundlag | GDPR Art. 6 grundlag | Art. 6(1)(f) legitim interesse |
| DPIA-status | Gennemfoert/planlagt/ikke paakreevet | Gennemfoert 2024-06-15 |
| FRIA-status | Gennemfoert/ikke paakreevet | Ikke paakreevet (privat sektor) |
| Menneskelig oversight | Beskrivelse af oversigt | HR-medarbejder gennemgaar alle AI-anbefalinger |
| Dataplacering | Hvor data behandles | Azure West Europe |
| DPA-status | Databehandleraftale? | Ja, underskrevet 2024-03-01 |
| Ejer | Ansvarlig person | Maria Jensen, HR-chef |
| Ibrugtagningsdato | Hvornaar systemet blev taget i brug | 2024-09-01 |
| Seneste review | Sidst gennemgaaet | 2025-12-15 |
| Naeste review | Planlagt naeste gennemgang | 2026-06-15 |

---

## 3. DPIA for AI - trin-for-trin {#dpia}

### Trin 1: Beskriv behandlingsaktiviteter
- AI-systemets navn, version og leverandoer
- Type AI-model (ML, deep learning, NLP, generativ AI)
- Persondata-kategorier der behandles
- Datakilder (direkte indsamling, tredjeparter, traeningsdata)
- Omfang og volumen af databehandling
- Kategorier af registrerede
- Tilsigtede output og afgoerelsestyper
- Datastroeme inkl. graenseoverskridende overfoersler

### Trin 2: Vurder noedvendighed og proportionalitet
- Behandlingsgrundlag for hver aktivitet
- Formaalsbegraensningsvurdering
- Dataminimeringsanalyse
- Noejagtighedskrav og -mekanismer
- Opbevaringsbegraensning og opbevaringspolitik
- Er AI genuint noedvendig vs. mindre indgribende alternativer?

### Trin 3: AI-specifik risikovurdering
- Model-opacity og forklarlighedsgab
- Risiko for traeningsdata-memorisering
- Bias-potentiale ved automatiserede afgoerelser
- Rettigheder: ret til forklaring, ret til sletnings indvirkning paa traenede modeller
- Model-drift og ydeevneforringelsesrisici
- Re-identifikationsrisici fra output
- Tredjeparts- og underdatabehandlerrisici

### Trin 4: Score risici
| Risikokategori | Sandsynlighed (1-5) | Alvorlighed (1-5) | Risikoscore | Mitigation |
|---------------|---------------------|-------------------|-------------|------------|
| Bias/diskrimination | ? | ? | ? | ? |
| Datalaek | ? | ? | ? | ? |
| Forkerte afgoerelser | ? | ? | ? | ? |
| Manglende transparens | ? | ? | ? | ? |
| Uautoriseret adgang | ? | ? | ? | ? |

### Trin 5: Definer foranstaltninger
- Tekniske: kryptering, pseudonymisering, differential privacy, federated learning
- Organisatoriske: adgangskontrol, uddannelse, audit trails
- AI-specifikke: machine unlearning, forklarlighedsvaerktojer, bias-monitorering
- Menneskelig oversight: review-koeer, tilsidesaettelsesmekanismer, eskaleringsprocesser

### Trin 6: Dokumenter hoeringer
- DPO-hoering og anbefalinger
- Hoering af registrerede/repraesentanter
- Interessent-input
- Godkendelse og underskrift

### Trin 7: Review-plan
- Fastlaeg revurderingsdato og -trigger
- Definer hvem der er ansvarlig for opfolgning

### Danske DPIA-skabeloner (download)
- **Datatilsynet AI-DPIA**: https://www.datatilsynet.dk/Media/638519770150276707/Skabelon%20til%20konsekvensanalyse%20ved%20AI.xlsx
- **KL/Kammeradvokaten**: https://www.kl.dk/media/41xfpieh/vaerktoej-dpia-i-ai-loesninger-skabelon-til-konsekvensanalyse-vedroerende-databeskyttelse-i-ai-projekter-dpia.docx
- **Dansk Industri (DI)**: https://www.danskindustri.dk/vi-radgiver-dig/virksomhedsregler-og-varktojer/ai/juridiske-ai-varktojer/konsekvensanalyse-datasikkerhed-ai-projekter/

---

## 4. Fundamental Rights Impact Assessment (FRIA) {#fria}

### Hvornaar er FRIA paakreevet?
- Ibrugtagere der er **offentlige myndigheder**
- Private enheder der leverer **offentlige tjenester**
- Ibrugtagere af specifikke hoejrisiko-systemer (kreditvaerdighed, livs-/sundhedsforsikring)

### DPIA vs. FRIA sammenligning
| Element | DPIA (GDPR Art. 35) | FRIA (AI Act Art. 27) |
|---------|--------------------|--------------------|
| Hvem | Dataansvarlig | Ibrugtager af hoejrisiko AI |
| Fokus | Persondata-beskyttelsesrisici | ALLE grundlaeggende rettigheder (EU Charter) |
| Omfang | Databehandling | Bredere: ikke-diskrimination, vaerdighed, retfaerdig rettergang, ytringsfrihed |
| Blokerende? | Ja (Art. 36 hoering) | Nej (dokumentationskrav) |
| Haandhaever | Datatilsynet | Digitaliseringsstyrelsen |

### FRIA-indhold (Art. 27)
1. Beskrivelse af processer hvor AI-systemet anvendes
2. Tidsperiode og frekvens for brug
3. Kategorier af beroorte personer/grupper
4. Specifikke risici for beroorte gruppers rettigheder
5. Beskrivelse af menneskelig oversight-foranstaltninger
6. Foranstaltninger ved materialisering af risici
7. Notificering til kompetent myndighed

---

## 5. AI Acceptable Use Policy skabelon {#policy}

### 1. Formaal og omfang
- Definerer godkendte AI-vaerktojer
- Angiver hvilke afdelinger/roller der maa bruge hvilke vaerktojer
- Relation til GDPR, AI Act og interne datapolitikker

### 2. Godkendte AI-vaerktojer (whitelist)
| Vaerktoj | Tier | Godkendt til | DPA | Dataplacering |
|----------|------|-------------|-----|--------------|
| ChatGPT Enterprise | Enterprise | Almen tekst, idegenerering | Ja | EU |
| Microsoft Copilot 365 | Enterprise | Dokumenter, e-mail, praesentation | Ja | EU |
| Claude Enterprise | Enterprise | Analyse, kode, tekst | Ja | Via cloud partner |
| [Internt AI-system] | Intern | [Specifik brug] | N/A | On-premise |

### 3. Dataklassifikation og AI-regler
| Niveau | Beskrivelse | Maa bruges i AI? |
|--------|------------|-----------------|
| **Offentlig** | Allerede offentligt tilgaengelig information | Ja |
| **Intern** | Generel intern information | Ja, med godkendte vaerktojer |
| **Fortrolig** | Forretningskritisk information | Kun med specifik godkendelse |
| **Strengt fortrolig** | Persondata, sundhedsdata, CPR, passwords, kildekode | NEJ - aldrig i eksterne AI |

### 4. Forbudte aktiviteter
- ALDRIG input: personoplysninger, kundedata, forretningshemmeligheder, sundhedsdata, CPR-numre, passwords
- ALDRIG brug personlige/gratis AI-konti til arbejdsformaal
- ALDRIG lad AI-output vaere eneste grundlag for vaesentlige afgoerelser
- ALDRIG del fortrolige oplysninger med AI uden specifik godkendelse

### 5. Menneskelig oversight
- AI-output SKAL gennemgaas af kompetent person foer brug
- Definer review- og godkendelsesprocesser
- Etabler eskaleringsprocesser for usikre AI-output

### 6. Transparens
- Oplys kunder/brugere naar AI bruges i kommunikation eller afgoerelser
- Maerk AI-genereret indhold passende
- Vedligehold fortegnelse over AI-stoettede afgoerelser

### 7. Uddannelse
- Obligatorisk uddannelse foer AI-adgang tildeles
- Aarlig genopfriskningsuddannelse
- Rollespecifik uddannelse for hoejrisiko-brug

---

## 6. AI-leverandoer due diligence {#vendor}

### Dokumenter at kraeve fra AI-leverandoerer
1. EU-overensstemmelseserklaring
2. CE-maerkning (hvis relevant)
3. Teknisk dokumentation (sammendrag)
4. Overensstemmelsescertifikat (hvis tredjepartsvurderet)
5. Kvalitetsstyringssystem-certificering
6. Auditrapporter
7. Databehandleraftale (GDPR-compliant)
8. DPIA/FRIA-resumeer

### 10 kritiske spoergsmaal
1. Hvornaar forventer I overensstemmelsesvurdering faerdig?
2. Hvilken vej: intern vurdering eller tredjepartsnotificeret organ?
3. Hvilke harmoniserede standarder anvender I?
4. Kvalitetsstyringssystem-status?
5. Kan I levere foreloebig risikostyringsdokumentation?
6. Har I udpeget EU-repraesentant (hvis ikke-EU)?
7. Kan I bekraefte GDPR-compliance og levere DPA?
8. Procedurer for model-aendringer?
9. Har I deltaget i regulatorisk sandkasse?
10. Datasletnings- og -opbevaringskapaciteter?

### Roede flag
- CE-maerkning uden ledsagende EU-overensstemmelseserklaering
- Naegtelse af formel compliance-dokumentation
- Vagt "compliance in progress" uden tidslinjer
- Biometrisk system der haevder selvvurdering uden standarder
- Ikke-EU leverandoer uden EU-repraesentant

---

## 7. Incident response for AI {#incident}

### Dobbelt rapporteringspligt
| Ramme | Myndighed | Frist | Trigger |
|-------|----------|-------|---------|
| AI Act (Art. 73) | Markedsovervaagningsmyndighed | 2-15 dage | Alvorlig AI-haendelse |
| GDPR (Art. 33) | Datatilsynet | 72 timer | Brud paa personoplysningssikkerhed |

### AI Act rapporteringsfrister
- **2 dage**: Udbredte kraenkelser af grundlaeggende rettigheder ELLER alvorlig/irreversibel forstyrrelse af kritisk infrastruktur
- **10 dage**: Potentiel doed
- **15 dage**: Alle andre alvorlige haendelser

### 5-faset incident response
1. **Forberedelse**: Udpeg team, etabler overvagning, opret skabeloner, uddannelse
2. **Detektion og vurdering**: Anomali-detektion, alvorlighedsklassifikation, triage, rapporteringspligt-afklaring
3. **Indeslutning**: Isoler systemer, bevar beviser, AENDR IKKE AI-system under undersoegelse
4. **Rapportering**: Officiel skabelon, GDPR 72-timers notifikation, underretning af beroorte
5. **Afhoelpning**: Korrigerende tiltag, opdater risikovurderinger, dokumenter laerdomme

---

## 8. Specifik AI-vaerktojscompliance {#tools}

### ChatGPT Enterprise
- Enterprise/Team/Edu-tiers tilbyder GDPR-compliant DPA
- Free/Plus-tiers tilbyder IKKE business DPA - forbjd brug
- Konfigurer zero data retention
- OpenAI: SOC 2 Type 2, ISO 27001:2022, ISO 27701:2019
- Dokumenter behandlingsgrundlag for hver aktivitet
- Tilfoej til behandlingsfortegnelse (Art. 30)

### Microsoft Copilot 365
- GDPR, ISO 27001, HIPAA, ISO 42001 certificeret
- Data bruges IKKE til at traene foundation-modeller
- **VIGTIGT (jan 2026)**: Anthropic blev standard-underbehandler - EU/EFTA-tenants har det deaktiveret som standard
- Konfigurer Sensitivity Labels og Microsoft Purview

### Claude (Anthropic)
- Enterprise tier med DPA tilgaengelig
- Tjek aktuel databehandlingsaftale og hosting-lokation
- Verificer EU-dataopbevaring via cloud partner

### Google Gemini for Workspace
- Enterprise tier med DPA
- EU-dataopbevaringsmuligheder tilgaengelige
- Tjek aktuelle underbehandlere

---

## 9. Danske ressourcer og skabeloner {#danske}

### Officielle danske ressourcer
| Ressource | Organisation | URL |
|-----------|-------------|-----|
| AI-regulering hovedside | Digitaliseringsstyrelsen | digst.dk/tilsyn/ai-forordningen/ |
| AI vejledning og sandkasse | Datatilsynet | datatilsynet.dk/regler-og-vejledning/kunstig-intelligens |
| "Inden I gaar i gang" (PDF) | Datatilsynet | datatilsynet.dk (soeg paa siden) |
| AI DPIA-skabelon (Excel) | Datatilsynet | Se link i DPIA-sektionen |
| Lov 467/2025 fuldtekst | Retsinformation | retsinformation.dk/eli/lta/2025/467 |
| Guide til virksomheder | Digitaliseringsstyrelsen | digst.dk/kunstig-intelligens/guides/ |
| Forbudt AI vejledning | Digitaliseringsstyrelsen | digst.dk (oktober 2025) |
| Juridisk AI-vaerktojskasse | DI | danskindustri.dk (se AI-vaerktojer) |
| Kommunal AI-vaerktojskasse | KL | kl.dk (juridisk AI-vaerktojskasse) |
| AI-portal juridisk vejledning | Dansk Erhverv | danskerhverv.dk (AI-portalen) |
| D-maerket certificering | D-maerket | d-seal.eu |
