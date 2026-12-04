# Agenttjek: kan en AI-assistent svare for jer?

Skillen giver et bud på, hvad en AI-assistent som ChatGPT, Claude, Copilot eller Perplexity kan finde på en virksomheds hjemmeside, når en kunde spørger den. Den henter forsiden og op til ni undersider, som en assistent ser dem: uden JavaScript, altså uden det, der først kommer frem, når browseren kører sidens egne programmer. Den tjekker også robots.txt, den fil, hvor en hjemmeside fortæller programmer, hvad de må hente, og skelner mellem bots, der træner modeller, og bots, der henter siden for en kunde.

Så svarer modellen på ti typiske kundespørgsmål og skal bygge hvert svar på ordrette citater fra siden. Et lille program afviser svar, hvor et citat ikke står ordret på siden. Du får én rapport, `rapport.html`, med grøn, gul, rød eller grå ved hvert spørgsmål, citaterne og konkrete råd. Du kan printe den som PDF fra browseren.

## Installér én gang
1. Pak zip-filen ud, så mappen `agenttjek` ligger i `.claude\skills\` i din brugermappe på Windows (skriv `%USERPROFILE%\.claude` i adresselinjen i Stifinder, og lav mappen `skills`, hvis den mangler) eller i `~/.claude/skills/` på Mac (Cmd+Shift+G i Finder).
2. Tjek, at computeren har Python 3: skriv `python --version` i en terminal (på Mac `python3 --version`).
3. Start Claude Code igen.

## Kør den
Skriv én linje i Claude Code: `kør agenttjek på https://www.eksempel.dk`
Første gang beder Claude Code om lov til at køre skillens Python-scripts og skrive i mappen. Sig ja. Rapporten kommer i en ny mappe med `agenttjek`, adressen og datoen i navnet, i den mappe, Claude Code arbejder i. Vil du have den et andet sted, så skriv fx `kør agenttjek på www.eksempel.dk i mappen "<sti>"`.

## Godt at vide
- En kørsel tager få minutter og bruger nogle tokens hos den model, du kører med.
- Skillen læser kun offentlige sider: højst ti pr. kørsel, med en pause mellem hver side, uden login og uden formularer. Sidernes tekst går kun til den model, du bruger i Claude Code.
- Spørgsmålene står i `spoergsmaal.md`, og du kan rette, fjerne eller tilføje dem.
- Rapporten viser, hvad der stod på siden den dag. Læs den igennem, før kunden får den.
