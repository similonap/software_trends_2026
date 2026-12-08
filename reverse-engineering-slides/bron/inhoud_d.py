"""Slides deel D: recht, begrippen, conclusie (vereenvoudigde versie). Stand van zaken: 5 december 2026."""
from helpers import *

D = []

D.append(slide('kb-recht', 'Wat mag? De Europese regels',
    tabel(['Wat wil je doen?', 'Mag het?'],
          [['Een programma **observeren en testen** terwijl je het gebruikt', '**Ja**. Een licentie kan dat **niet** verbieden'],
           ['**Decompileren** om een fout te herstellen', '**Ja**, voor wie het programma rechtmatig heeft, voor zover nodig'],
           ['**Decompileren** zodat een ander programma ermee kan samenwerken', '**Ja, strikt**: enkel als het onmisbaar is en enkel de nodige delen'],
           ['Dat resultaat gebruiken voor een **kopie** van het programma', '**Nee**']], [52, 48], 30)
    + row(card('Altijd de voorwaarde', 'Je moet het programma **rechtmatig** hebben. Een gelekte versie (GTA VI) valt erbuiten.', size=30),
          rood('Apart geregeld', 'Een **beveiliging kraken** (DRM), bedrijfsgeheimen, octrooien, inbreken in **andermans** systeem.', size=30), gap=28, align='stretch')
    + p('Europese Softwarerichtlijn (2009/24/EG), in België boek XI van het Wetboek van economisch recht. Geen juridisch advies.', 26, '#595959'),
"""Wat mag in Europa? De Softwarerichtlijn uit 2009, in België boek 11 van het Wetboek van economisch recht. We overlopen de tabel.

Observeren en testen tijdens gebruik mag, geen licentie verbiedt het: Ruffle, Wine, PhotoCraft. Decompileren om een fout te herstellen mag voor wie het rechtmatig heeft, voor zover nodig, zoals in de zaak van Selor. Decompileren voor samenwerking met een ander programma mag enkel als het onmisbaar is, en enkel voor de nodige delen. Niet toegelaten: dat gebruiken om een kopie te maken.

Onderaan: je moet het programma altijd rechtmatig hebben, een gelekte versie zoals bij GTA VI valt erbuiten. En DRM kraken, technische kopieerbeveiliging omzeilen, is apart geregeld, net als bedrijfsgeheimen, octrooien en inbreken. Daar is het risico het grootst.

Die vier gevallen ken je voor het examen. Geen juridisch advies: twijfel je, vraag een jurist.""",
["Observeren en testen: ja, licentie kan het niet verbieden",
 "Decompileren: fout herstellen ja; samenwerking ja maar strikt; kopie nee",
 "Voorwaarde: rechtmatig exemplaar (niet bij een lek)",
 "DRM kraken, bedrijfsgeheim, octrooi, inbreken: apart",
 "Examen: de vier gevallen",
 "→ Wat zeggen de rechters?"], kern=True, bron='Richtlijn 2009/24/EG art. 5, 6, 8; HvJ C-13/20 Top System (06/10/2021)'))

D.append(slide('case-recht', 'Wat zeggen de rechters?',
    tabel(['Zaak', 'Wat gebeurde er?', 'Uitspraak'],
          [['**SAS v. WPL** (EU, 2012)', 'Software nagebouwd door ze te **observeren en testen**', '**Mag**: functies en bestandsformaten zijn niet beschermd'],
           ['**Google v. Oracle** (VS, 2021)', 'De **namen** van de Java-API overgenomen, de code zelf geschreven', '**Mag** (fair use)'],
           ['**Blizzard v. bnetd** (VS, 2005)', 'Battle.net-server nagebouwd, maar de licentie verbood het', '**Verloren**. In de EU kan een licentie dat niet verbieden'],
           ['**Nintendo v. Yuzu** (VS, 2024)', 'Switch-emulator die **sleutels** van de console nodig had', '$ 2,4 miljoen, project gestopt'],
           ['**Activision v. EngineOwning** (2024)', 'Cheats verkocht die de beveiliging omzeilden', '$ 14,5 miljoen']], [26, 42, 32], 28)
    + p('Het patroon: bijna nooit gaat het om **decompileren** op zich, wel om **beveiliging omzeilen**, een **contract**, of **code verspreiden**.', 32, ROOD),
"""Vijf zaken. De belangrijkste: SAS tegen World Programming, 2012. WPL bouwde de statistieksoftware van SAS na door ze te observeren en testen. Het Europees Hof: functies en bestandsformaten zijn niet beschermd, de code wel. Het model van PhotoCraft en Ruffle.

Google tegen Oracle, 2021: de Java-API overnemen met eigen code was volgens het Amerikaanse Hooggerechtshof fair use, een Amerikaanse uitzondering in het auteursrecht voor redelijk gebruik. Blizzard tegen bnetd, 2005: de makers van de Battle.net-kloon verloren door een licentie die reverse engineering verbood. In Europa kan een licentie dat niet: dezelfde daad, ander recht.

Nintendo tegen Yuzu, 2024: de emulator, die de Switch nabootst op een pc, had de sleutels van de console nodig om games te ontsleutelen, schikking van 2,4 miljoen dollar, project gestopt. Activision kreeg 14,5 miljoen dollar van EngineOwning, voor cheats die de beveiliging omzeilden.

In rood: zelden decompileren op zich, wel beveiliging omzeilen, een contract breken of verspreiden. Je doel en wat je verspreidt bepalen het risico, niet de techniek.""",
["SAS v. WPL (2012): observeren en nabouwen mag; functies, formaten niet beschermd",
 "Google v. Oracle (2021): API-namen overnemen = fair use",
 "bnetd (2005): verloren door licentie; in EU kan licentie dat niet verbieden",
 "Yuzu $2,4 mln (sleutels); EngineOwning $14,5 mln (cheats)",
 "Patroon: omzeilen, contract, verspreiden; niet decompileren op zich",
 "→ Vijf vragen voor je begint"],
    bron='HvJ C-406/10 (02/05/2012); 593 U.S. 1 (2021); 422 F.3d 630 (8th Cir. 2005); Nintendo Life (03/2024); TorrentFreak (2024)', case='Recht'))

D.append(slide('ethiek', 'Vijf vragen voor je begint',
    ul(['Heb ik het **recht** om dit bestand te onderzoeken?',
        'Wat is mijn **doel**, en heb ik er reverse engineering voor nodig? Misschien is er documentatie',
        '**Waar** doe ik het? Malware: enkel in een afgesloten virtuele machine',
        'Wat doe ik met wat ik vind? Een lek meld je **gecoördineerd**: eerst aan de maker, niet meteen publiek',
        '**Wie** krijgt mijn gegevens te zien, ook de **AI-aanbieder**?'], size=36, ordered=True)
    + row(groen('In België: een wettelijk kader', 'Sinds **15 februari 2023** kan je een lek in andermans systeem melden bij het **CCB** zonder vervolging, **onder voorwaarden**: niet verder gaan dan nodig, de organisatie verwittigen, niets publiceren zonder toestemming.', size=30),
          rood('Ook bij AI', 'Een programma of je code naar een AI-dienst sturen is **gegevens delen**. Mag dat van de licentie, je werkgever of je klant?', size=30), gap=28, align='stretch'),
"""Vijf vragen voor je begint. Eén: heb ik het programma rechtmatig? Twee: wat is mijn doel, en is het nodig? Documentatie of de maker vragen is sneller en risicoloos. Drie: waar? Malware enkel in een afgesloten virtuele machine, die je weggooit als het misgaat. Vier: wat doe ik met een lek? Gecoördineerd melden, eerst aan de maker, pas daarna publiek.

Linksonder: sinds 15 februari 2023 kan je in België een lek in andermans systeem melden bij het CCB, het Centrum voor Cybersecurity België, zonder vervolging. Enkel als je niet verder gaat dan nodig, zonder kwaad opzet, de organisatie verwittigt en niets publiceert zonder toestemming van het CCB.

Vijf, nieuw door deze trends: wie ziet mijn gegevens? Stuur je code naar een AI-dienst, dan deel je ze met de aanbieder. Mag dat van de licentie, je werkgever of je klant?""",
["1 recht · 2 doel (documentatie?) · 3 plaats (malware: VM) · 4 melden · 5 gegevens (AI)",
 "Gecoördineerd melden: eerst de maker, dan publiek",
 "België sinds 15/02/2023: melden bij het CCB zonder vervolging, onder voorwaarden",
 "AI-dienst = gegevens delen",
 "→ Begrippen"],
    bron='CCB, kader voor het melden van kwetsbaarheden (sinds 15/02/2023; NIS2-wet van 26/04/2024); DLA Piper (06/2023)'))

D.append(slide('begrippen', 'Begrippenlijst',
    grid2(['**Reverse engineering**: een afgewerkt product onderzoeken om te begrijpen hoe het werkt',
           '**Ownership**: in Rust heeft elke waarde één eigenaar',
           '**Geheugenveilig**: geheugenfouten zoals use-after-free kunnen niet voorkomen',
           '**Option / Result**: Rust zonder null en zonder exceptions',
           '**Disassembler / decompiler**: machinecode → assembly / leesbaardere code',
           '**Statische / dynamische analyse**: zonder / met uitvoeren',
           '**Symbolen / strippen**: namen in een programma / die namen verwijderen',
           '**Threat model**: tegen wie verdedig je, en hoeveel tijd heeft die?',
           '**Obfuscation**: code onleesbaar maken met hetzelfde gedrag',
           '**Virtualisatie**: code omzetten naar een eigen geheime instructieset',
           '**Never trust the client**: beslissingen horen op de server',
           '**Source map**: geminificeerde code → je originele bestanden',
           '**Patch diffing**: oud en nieuw vergelijken om het lek te vinden',
           '**Harvest now, decrypt later**: nu versleuteld opslaan, later ontcijferen',
           '**Anti-debugging**: de app kijkt of iemand meekijkt; te omzeilen',
           '**REA**: geeft reverse-engineeringtools aan AI-agents (skill + MCP)',
           '**Controleerbaar ≠ juist**: weten waar iets vandaan komt is geen garantie',
           '**White-box / black-box**: in de code kijken / enkel het gedrag bekijken',
           '**Oracle**: het origineel als scheidsrechter',
           '**Clean room**: team A beschrijft, team B bouwt zonder het origineel te zien'], size=25),
"""Dit zijn de begrippen die je op het examen met een voorbeeld uit de les moet kunnen uitleggen.

Let op de paren. Disassembler maakt assembly, decompiler leesbaardere code. Statisch is zonder uitvoeren, dynamisch met. White-box kijkt in de code, black-box naar het gedrag.

De drie onderaan horen samen: black-box is hoe je kijkt, het oracle hoe je controleert, clean room hoe je bewijst dat je niets kopieerde. Probeer bij elk begrip zelf een voorbeeld te bedenken.""",
["Paren: disassembler/decompiler, statisch/dynamisch, white-/black-box",
 "Trend 2: black-box (kijken), oracle (controleren), clean room (bewijzen)",
 "Examen: definitie + voorbeeld"]))

D.append(slide('conclusie', 'Wat neem je mee?',
    ul(['**Compileren gooit informatie weg**, maar de logica blijft. Rust verbergt veel, niet alles',
        '**Alles wat je levert, kan gelezen worden**: geen geheimen in de app, beslissingen op de server',
        '**Bescherming koopt tijd**, geen veiligheid',
        '**AI-agents** maken reverse engineering goedkoop, maar begrijpen ≠ correct doen',
        '**Nabouwen zonder te kijken** mag in Europa, maar clean room moet je kunnen **aantonen**'], size=37, ordered=True)
    + spacer()
    + groen('Oefen legaal', 'Neem een **eigen** project, bouw een release en kijk wat je terugvindt: namen, paden, sleutels.', size=34, flex='none')
    + p('Bij elke bewering: **wie zegt dit, over welk bestand, en hoe controleer ik het?**', 36, '#595959'),
"""Vijf dingen om mee te nemen. Eén: compileren gooit namen en structuur weg, de logica blijft, en Rust verbergt veel maar niet alles. Twee: alles wat je levert kan gelezen worden, dus geen geheimen in je app en beslissingen op de server. Drie: bescherming koopt tijd, geen veiligheid, denk aan Denuvo. Vier: agents maken reverse engineering goedkoop, maar begrijpen is niet correct doen, en controleerbaar is niet juist. Vijf: nabouwen zonder te kijken mag in Europa, maar clean room moet je aantonen.

In het groen: oefen op je eigen project. Bouw een release en kijk wat je terugvindt: namen, paden, misschien sleutels.

En vraag bij elke bewering, van tool, agent, GitHub-project of deze les: wie zegt dit, over welk bestand, en hoe controleer ik het?""",
["1 informatie weg, logica blijft · 2 alles leesbaar: geen geheimen, server beslist · 3 bescherming koopt tijd",
 "4 AI goedkoop, begrijpen ≠ correct · 5 black-box mag, clean room aantonen",
 "Oefen op je eigen build",
 "Wie zegt dit, over welk bestand, hoe controleer ik het?"]))

D.append(slide('vragen', 'Vragen?',
    p('Discussie: als een AI-agent in een week een programma van je concurrent kan nabouwen door enkel te kijken wat het doet, **mag** dat dan? En wat betekent dat voor **jouw** product?', 40)
    + spacer()
    + p('De bronnen staan onderaan elke slide en in de cursustekst.', 32, '#595959'),
"""Een vraag om over na te denken: een AI-agent bouwt in een week het programma van je concurrent na, enkel door te kijken wat het doet. Mag dat? Denk aan idee tegenover code, SAS tegen World Programming en de clean room. En omgekeerd: wat blijft er van jouw product nog geheim? (Laat even reageren.)

Zijn er nog vragen? De bronnen staan onderaan elke slide en in de cursustekst. Bedankt, en tot in de volgende les.""",
["Discussie: nabouwen met AI, mag dat? En jouw product?",
 "Idee vs code, SAS v. WPL, clean room"]))
