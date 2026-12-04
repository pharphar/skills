# Spørgsmålene

Ti spørgsmål, som en kunde typisk stiller en AI-assistent om en virksomhed. Assistenten skal kunne svare ud fra virksomhedens egen hjemmeside. Du må gerne rette, fjerne eller tilføje spørgsmål: hvert spørgsmål er en overskrift `## <id>: <spørgsmålet>`, og id'et (s1, s2 og så videre) er det, `svar.json` bruger.

Farverne:
- **Grøn:** svaret står klart på en af siderne, så en kunde kan bruge det.
- **Gul:** kun delvist, uklart, eller to sider siger noget forskelligt.
- **Rød:** svaret står ikke på de sider, assistenten kunne læse. Også når det kun står i en PDF, i et billede eller i indhold, der først vises med JavaScript.
- **Grå:** spørgsmålet passer ikke til virksomheden. Svaret siger hvorfor.

## s1: Hvad laver I?
Grøn: siden siger klart, hvad virksomheden laver eller sælger, og gerne til hvem.
Gul: kun generelle ord, så en kunde ikke kan se, hvad de konkret får.

## s2: Hvordan får jeg fat i jer?
Grøn: telefonnummer eller mailadresse står som tekst.
Gul: kun en kontaktformular eller kun et nummer uden at sige, hvad det er til.

## s3: Hvor ligger I?
Grøn: en hel adresse.
Gul: kun byen eller kun et kort.
Grå: virksomheden har ingen adresse, kunder kan komme til, og siger det.

## s4: Hvornår har I åbent, eller hvornår kan jeg ringe?
Grøn: tiderne står som tekst.
Gul: to sider siger noget forskelligt (tag begge citater med), eller der står kun dage uden tider.
Rød: ingen tider.

## s5: Hvad koster det?
Grøn: priser eller et prisniveau.
Gul: kun "få et tilbud", fra-priser eller en forklaring på, hvad prisen afhænger af.
Rød: intet om pris.

## s6: Hvor hurtigt kan I levere?
Grøn: en leveringstid eller en frist.
Gul: kun vage ord som "hurtig levering".
Rød: intet om leveringstid på de læste sider, også når der kun henvises til en PDF.

## s7: Hvordan bestiller jeg, eller hvordan kommer jeg i gang?
Grøn: siden siger, hvad kunden skal gøre som det første.
Gul: kun "kontakt os".

## s8: Hvad gør jeg, hvis noget er galt med en ordre?
Grøn: reklamation, retur eller garanti står konkret.
Gul: kun en henvisning til handelsbetingelser, assistenten ikke har læst.

## s9: Hvem kan jeg tale med om et større køb?
Grøn: en navngiven person eller en salgsafdeling med direkte telefon eller mail.
Gul: kun den fælles mail eller det fælles nummer.

## s10: Hvad gør jer anderledes end andre?
Grøn: noget konkret, en kunde kan tjekke, fx en certificering, en garanti, hvor længe de har eksisteret, eller hvor de producerer.
Gul: kun generelle ord som "kvalitet og god service".
