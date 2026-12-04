# AI Datasikkerhed - Komplet Guide

**KRITISK: DYNAMISK OPSLAG OBLIGATORISK** - Denne fil er en NAVIGATIONSGUIDE, IKKE den endelige sandhed.
Du SKAL for HVERT run:
1. **SOEGE paa web**: "AI security best practices [aktuel maaned] [aktuel aar]" + "OWASP LLM top 10 [aktuel aar]" + "NIST AI RMF update [aktuel aar]"
2. **HENTE seneste OWASP**: WebFetch paa owasp.org for Top 10 for LLM Applications
3. **TJEKKE ISO 42001**: "ISO 42001 update [aktuel aar]" for eventuelle revisioner
4. **SOEGE haendelser**: "AI security breach [aktuel aar]" + "AI data leak [aktuel aar]" for aktuelle trusler
5. **SOEGE vaerktojer**: "AI security tools [aktuel aar]" for nyeste vaerktojer og frameworks
6. **ALDRIG praesentere information fra denne fil som aktuel** uden verifikation

Alt indhold nedenfor er BASELINE-KONTEKST fra research-tidspunktet. Teknologien udvikler sig HURTIGT - VERIFICER ALTID.

---

## Indholdsfortegnelse
1. [Internationale standarder og frameworks](#standarder)
2. [AI-specifikke sikkerhedsrisici](#risici)
3. [Tekniske sikkerhedsforanstaltninger](#tekniske)
4. [Organisatoriske sikkerhedsforanstaltninger](#organisatoriske)
5. [Privacy-bevarende AI-teknikker](#privacy)
6. [Cloud AI og dataresidens](#cloud)
7. [AI-leverandoerstyring](#leverandoer)
8. [Incident response for AI](#incident)
9. [LLM-specifikke sikkerhedsrisici](#llm)

---

## 1. Internationale standarder og frameworks {#standarder}

### ISO/IEC 42001:2023 - AI Management System
- Foerste internationale standard for AI-styringssystemer
- Certificerbar standard (som ISO 27001)
- Daekker: AI-politik, risikostyring, ydeevne, forbedring
- **Kerneomraader**: Ansvarlig AI-udvikling, interessenthensyn, datakvalitet, bias-haandtering
- **Anneks A**: Kontrolmaal for AI-systemer
- **Anneks B**: Implementeringsvejledning
- **Anneks C**: AI-specifikke risici og muligheder
- **Relevans**: Demonstrerer compliance med EU AI Act's risikostyringskrav

### ISO/IEC 27001:2022 - Informationssikkerhed
- Grundlaeggende ramme for informationssikkerhed
- **AI-relevant**: Daekker dataklassifikation, adgangsstyring, kryptering, leverandoerstyring
- **Integration med AI**: Brug som basis og tilfoej AI-specifikke kontrolmaal fra ISO 42001

### ISO/IEC 27701:2019 - Privacy Information Management
- Udvidelse af ISO 27001 specifikt for persondata
- **AI-relevant**: Privacy-by-design, DPIA-processer, registreredes rettigheder

### NIST AI Risk Management Framework (AI RMF 1.0)
- Udviklet af US National Institute of Standards and Technology
- **Fire kernefunktioner**: GOVERN, MAP, MEASURE, MANAGE
- **GOVERN**: Organisatorisk governance for AI-risikostyring
- **MAP**: Kontekstualisering af AI-risici
- **MEASURE**: Analyse og monitorering af AI-risici
- **MANAGE**: Prioritering og haandtering af AI-risici
- **Relevans**: Supplerer EU AI Act med praktisk risikostyringsmetodik

### OWASP Top 10 for LLM Applications
Vigtigste sikkerhedsrisici for LLM-applikationer (VERIFICER SENESTE VERSION):
1. Prompt Injection
2. Insecure Output Handling
3. Training Data Poisoning
4. Model Denial of Service
5. Supply Chain Vulnerabilities
6. Sensitive Information Disclosure
7. Insecure Plugin Design
8. Excessive Agency
9. Overreliance
10. Model Theft

---

## 2. AI-specifikke sikkerhedsrisici {#risici}

### Datarelaterede risici
| Risiko | Beskrivelse | Konsekvens | Mitigation |
|--------|------------|------------|------------|
| **Data poisoning** | Ondsindet manipulation af traeningsdata | Bias, fejlagtige output, bagdoere | Dataintegritetskontrol, proveniens-sporing |
| **Data leakage** | Utilsigtet afsloering af traeningsdata | GDPR-overtraedelse, forretningshemmeligheder | Differential privacy, output-filtrering |
| **Membership inference** | Afgoere om specifikke data var i traening | Privacy-brud | Differential privacy, regularisering |
| **Model inversion** | Rekonstruere traeningsdata fra model | Afsloering af persondata | Output-begransning, differentialprivacy |
| **Data extraction** | Direkte udtraekke data fra modeller | IP-laek, persondata-laek | Input/output-filtrering |

### Modelrelaterede risici
| Risiko | Beskrivelse | Konsekvens | Mitigation |
|--------|------------|------------|------------|
| **Model theft** | Kopiering/reverse-engineering af model | IP-tab, konkurrencefordel tabt | Adgangskontrol, rate limiting, watermarking |
| **Adversarial attacks** | Input designet til at narre model | Forkerte afgoerelser | Adversarial training, input-validering |
| **Prompt injection** | Manipulation af LLM via input | Uautoriserede handlinger, data-laek | Input-sanitering, sandboxing |
| **Jailbreaking** | Omgaaelse af sikkerhedsguardrails | Skadeligt output | Robuste guardrails, red-teaming |

### Infrastrukturrelaterede risici
| Risiko | Beskrivelse | Konsekvens | Mitigation |
|--------|------------|------------|------------|
| **Supply chain attacks** | Kompromitterede modeller/biblioteker | Bagdoere, malware | Proveniensverifikation, signerede modeller |
| **API-misbrug** | Overforbrug eller misbrug af AI-API'er | Omkostninger, datalaek | Rate limiting, autentificering, logging |
| **Uautoriseret adgang** | Adgang til modeller/data uden tilladelse | Databraek | Zero-trust, MFA, RBAC |

---

## 3. Tekniske sikkerhedsforanstaltninger {#tekniske}

### Kryptering
- **Data at rest**: AES-256 for traeningsdata, modelvaegte, logs
- **Data in transit**: TLS 1.3 for al kommunikation med AI-systemer
- **Data in use**: Homomorphic encryption (hvor muligt), Trusted Execution Environments (TEE)
- **Noeglestyring**: Centraliseret key management, regelmaessig rotation

### Adgangsstyring
- **Princip om mindste privilegier** for AI-systemadgang
- **Role-Based Access Control (RBAC)**: Differentieret adgang til modeller, data, konfiguration
- **Multi-Factor Authentication (MFA)**: Obligatorisk for AI-systemadministration
- **API-noeglestyring**: Rotation, scoping, overvagning
- **Audit trails**: Log alle adgange til AI-systemer og data

### Netvaerkssikkerhed
- **Segmentering**: Isoler AI-traeningsmiljoer fra produktionsmiljoer
- **Firewall-regler**: Begraens AI-systemers netvaerksadgang
- **VPN/Private Link**: For kommunikation med cloud AI-tjenester
- **DLP (Data Loss Prevention)**: Overvag dataudstroemning fra AI-systemer

### Input/Output-sikkerhed
- **Input-validering**: Sanitering af alle input til AI-modeller
- **Output-filtrering**: Fjern potentielt folsomme data fra output
- **Rate limiting**: Begraens antal forespoorgsler for at forhindre misbrug
- **Content filtering**: Bloker skadeligt eller upassende output

### Overvagning og logging
- **Model monitoring**: Overvag for drift, degradering, anomalier
- **Audit logging**: Log alle interaktioner med AI-systemer (GDPR Art. 30 compliance)
- **Anomali-detektion**: Identificer usaedvanlige moenstre i AI-brug
- **Alerting**: Automatiske alarmer ved sikkerhedshaendelser
- **Retention**: Definer opbevaringsperioder for logs (balancer sikkerhed vs. GDPR)

---

## 4. Organisatoriske sikkerhedsforanstaltninger {#organisatoriske}

### AI Governance-struktur
1. **AI-ansvarlig/AI-officer**: Overordnet ansvar for AI-compliance og sikkerhed
2. **AI-etikkomite**: Tvaerfaglig gruppe (IT, jura, forretning, HR) der vurderer AI-initiativer
3. **DPO-involvering**: Databeskyttelsesraadgiver SKAL inddrages i AI-projekter
4. **AI-register**: Centralt register over alle AI-systemer i organisationen (EU AI Act krav)

### Politikker og procedurer
- **AI Acceptable Use Policy**: Regler for medarbejderes brug af AI-vaerktojer
- **AI Development Policy**: Standarder for udvikling/indkoob af AI-systemer
- **Data Governance Policy**: Regler for data brugt i AI (kvalitet, adgang, retention)
- **AI Vendor Policy**: Krav til leverandoerer af AI-loesninger
- **AI Incident Response Policy**: Procedure ved AI-sikkerhedshaendelser

### Uddannelse og awareness
- **AI-literacy** (EU AI Act Art. 4 krav - I KRAFT FRA 2. FEB 2025)
- Regelmaessig uddannelse for ALLE medarbejdere der bruger AI
- Specialiseret uddannelse for AI-udviklere og -operatoerer
- Awareness om AI-risici, GDPR og EU AI Act

### Dokumentation
- **Behandlingsfortegnelse** (GDPR Art. 30) inkl. AI-behandlinger
- **DPIA-dokumentation** for AI-systemer
- **Teknisk dokumentation** (EU AI Act Art. 11 for hoejrisiko)
- **Risikovurderinger** loebendes opdateret
- **Audit-rapporter** fra interne/eksterne reviews

---

## 5. Privacy-bevarende AI-teknikker {#privacy}

### Federated Learning
- Model traenes lokalt paa hvert deltagers data
- Kun model-opdateringer (gradienter) deles - IKKE raa data
- **Fordele**: Data forbliver lokal, reducerer GDPR-overfoorselsproblemer
- **Ulemper**: Kommunikationsomkostninger, gradient leakage-risiko
- **Anbefaling**: Kombiner med Secure Aggregation og Differential Privacy

### Differential Privacy
- Matematisk garanti: Individual datapunkt kan ikke identificeres i output
- Tilfojer kaliberet stoej til data eller model
- **Epsilon (e)**: Privacybudget - lavere = mere privacy, hoejere = mere utility
- **Praktisk**: e < 1 = staerk privacy, e = 1-10 = moderat, e > 10 = svag
- **Implementering**: Tilgaengelig i TensorFlow Privacy, PyTorch Opacus, Apple/Google SDKs

### Homomorphic Encryption
- Beregninger paa krypterede data uden dekryptering
- **Fully Homomorphic (FHE)**: Alle beregninger mulige, men MEGET langsomt
- **Partially Homomorphic**: Begransede operationer, mere praktisk
- **Status**: Stadig primert forskningsfase for ML, men fremskridt sker

### Secure Multi-Party Computation (SMPC)
- Flere parter beregner felles resultat uden at afslore individuelle inputs
- **AI-anvendelse**: Felles modeltreaning uden datadeling
- **Ulempe**: Hoj kommunikationsomkostning

### Syntetiske data
- Kunstigt genererede data der bevarer statistiske egenskaber
- Falder UDENFOR GDPR naar genuint syntetiske (ingen 1:1 mapping til relle personer)
- **Risiko**: For "taette" syntetiske data kan stadig afsloere individer
- **Validering**: Test altid for re-identifikationsrisiko

### Anonymisering vs. Pseudonymisering
- **Anonymisering**: Irreversibelt - data er IKKE personoplysninger (falder UDENFOR GDPR)
- **Pseudonymisering**: Reversibelt med nogle - data ER stadig personoplysninger (GDPR gaelder)
- **AI-kontekst**: Sand anonymisering af traeningsdata er ekstremt svaert pga. model memorization

---

## 6. Cloud AI og dataresidens {#cloud}

### EU-dataresidens for AI-tjenester
- **Krav**: GDPR kraever at personoplysninger beskyttes uanset behandlingssted
- **Praktisk**: Vaelg ALTID EU-region for cloud AI-tjenester med persondata
- **Data residency vs. data sovereignty**: Residency = data opbevares i EU; Sovereignty = data underlagt EU-lov

### Specifikke cloud-udbydere (VERIFICER AKTUELLE TILBUD)
| Udbyder | EU-region | AI-tjenester tilgaengelige i EU | Bemaarkning |
|---------|-----------|-------------------------------|------------|
| Azure | West Europe, North Europe | Azure OpenAI, Cognitive Services | Data processing within EU mulig |
| AWS | Frankfurt, Ireland, Stockholm | Bedrock, SageMaker | EU-regioner tilgaengelige |
| Google Cloud | Belgium, Netherlands, Finland | Vertex AI, Gemini | EU-data residency mulig |
| Anthropic | Via cloud partners | Claude API | Tjek databehandlingsaftale |
| OpenAI | Via Azure EU region | GPT-API | Enterprise tier med EU-hosting |

### Databehandleraftale (DPA) for AI-tjenester
ALTID kraevet naar tredjepart behandler personoplysninger via AI:
- **GDPR Art. 28**: Skriftlig aftale OBLIGATORISK
- **Indhold**: Behandlingens formaal, varighed, type data, kategorier af registrerede
- **Underbehandlere**: AI-udbyder SKAL informere om underbehandlere
- **Sikkerhedsforanstaltninger**: Specificerede tekniske og organisatoriske tiltag
- **Audit-rettigheder**: Dataansvarlig SKAL have ret til at auditere
- **Sletning/returnering**: Ved ophoor af aftale

---

## 7. AI-leverandoerstyring {#leverandoer}

### Due diligence-tjekliste for AI-leverandoerer
1. **Databehandlingsaftale**: Er der en GDPR-compliant DPA?
2. **Dataplacering**: Hvor behandles og opbevares data?
3. **Underleverandoerer**: Hvem er sub-processors, og hvor er de?
4. **Sikkerhedscertificeringer**: ISO 27001, SOC 2, ISO 42001?
5. **GDPR-compliance**: Dokumenteret compliance-program?
6. **AI Act-compliance**: Forberedelse paa EU AI Act-krav?
7. **Databrug**: Bruger leverandoeren data til at forbedre egne modeller?
8. **Sletning**: Hvad sker med data ved ophoor?
9. **Incident response**: Procedure for databraek og notifikation?
10. **Transparens**: Kan leverandoeren forklare AI-systemets funktion?

### Kritiske spoergsmaal til AI-leverandoerer
- "Bruges vores data til at traene jeres modeller?"
- "Kan vi faa en EU-hosted version?"
- "Hvordan haandterer I sletningsanmodninger?"
- "Hvem er jeres underbehandlere?"
- "Kan vi auditere jeres sikkerhedsforanstaltninger?"
- "Hvad er jeres breach notification-procedure?"
- "Er I forbredt paa EU AI Act-compliance?"

---

## 8. Incident response for AI {#incident}

### AI-specifikke sikkerhedshaendelser
- **Datalaek via AI-output**: Model afslorer traeningsdata
- **Prompt injection-angreb**: Uautoriseret adgang via manipulerede inputs
- **Model poisoning opdaget**: Kompromitteret model i produktion
- **Bias-haendelse**: AI-system diskriminerer bestemte grupper
- **Uautoriseret adgang**: Til AI-systemer eller traeningsdata
- **Modeltyveri**: Kopiering eller extraction af proprietare model

### Incident response-procedure
1. **Identifikation**: Detekter og klassificer haendelsen
2. **Indeslutning**: Isoler paavirkede AI-systemer oejeblikkelig
3. **GDPR-notifikation**: Vurder om haendelsen er et "personal data breach"
   - Datatilsynet: Notifikation INDEN 72 TIMER (Art. 33)
   - Registrerede: Notifikation "uden unoedstoette forsinkelse" ved hoej risiko (Art. 34)
4. **Analyse**: Undersog omfang, aarsag, paavirkede data
5. **Afhoelpning**: Fix saarbarhed, gen-deploy sikker version
6. **Dokumentation**: Fuld dokumentation af haendelsen og respons
7. **Laering**: Opdater sikkerhedsforanstaltninger baseret paa laerdomme

---

## 9. LLM-specifikke sikkerhedsrisici {#llm}

### Prompt Injection
- **Direkte**: Bruger indsaetter ondsindet instruktion i prompt
- **Indirekte**: Ondsindet instruktion skjult i data som LLM processer
- **Mitigation**: Input-sanitering, system prompt-hardening, output-validering, privilegieseperation

### Data Leakage
- **Traeningsdatalaek**: LLM genproducerer traeningsdata
- **Kontekstlaek**: LLM afslorer information fra andre brugeres sessioner
- **Systempromptek**: LLM afslorer systemprompt eller virksomhedslogik
- **Mitigation**: Data-klassifikation, output-filtrering, isolation af brugersessioner

### Overreliance
- Medarbejdere stoler blindt paa AI-output
- **Risiko**: Forkerte juridiske, medicinske eller forretningsafgoerelser
- **Mitigation**: Uddannelse, "AI kan tage fejl"-advarsler, menneskelig review-proces

### Shadow AI
- Medarbejdere bruger uautoriserede AI-vaerktojer
- **Risiko**: Data sendes til ukendte tredjeparter, ingen GDPR-compliance
- **Mitigation**: AI Acceptable Use Policy, godkendte AI-vaerktoojer, DLP-kontroller, awareness
