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
"""Dan de vraag die al de hele les terugkomt: wat mag er in Europa? De regels staan in de Europese Softwarerichtlijn uit 2009. In België is die omgezet in boek elf van het Wetboek van economisch recht.

Laten we de tabel samen overlopen.

Een programma observeren en testen terwijl je het gebruikt, mag. Een licentie kan dat niet verbieden. Dat is de basis van black-box: Ruffle, Wine en PhotoCraft.

Decompileren om een fout te herstellen mag ook, voor wie het programma rechtmatig heeft, en voor zover het nodig is. Dat is de Belgische zaak van Selor die we eerder zagen.

Decompileren zodat een ander programma ermee kan samenwerken, mag eveneens, maar strikt: enkel als het onmisbaar is, en enkel de delen die je nodig hebt.

Wat niet mag, is dat resultaat gebruiken om een kopie van het programma te maken.

Onderaan nog twee dingen om te onthouden. Altijd geldt de voorwaarde dat je het programma rechtmatig hebt. Een gelekte versie, zoals bij GTA VI, valt erbuiten. En een beveiliging kraken, bedrijfsgeheimen, octrooien en inbreken in andermans systeem zijn apart geregeld. Daar loop je het meeste risico.

Een disclaimer: dit is geen juridisch advies. Twijfel je, vraag het dan aan een jurist.""",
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
"""Wat zeggen de rechters? Vijf zaken.

De belangrijkste voor ons is Europees: SAS tegen World Programming, uit 2012. World Programming bouwde de statistische software van SAS na, door ze te observeren en te testen. Het Europees Hof oordeelde dat de functies van een programma en de bestandsformaten niet beschermd zijn door auteursrecht. Dat is precies het model van PhotoCraft en Ruffle.

Google tegen Oracle, uit 2021. Google nam voor Android de namen en de structuur van de Java-API over, maar schreef de code zelf. Het Amerikaanse Hooggerechtshof vond dat toegelaten, als fair use.

Blizzard tegen bnetd, uit 2005. Dat is de nagebouwde Battle.net-server die we eerder zagen. De makers verloren, omdat ze een licentie aanvaard hadden die reverse engineering verbood. In Europa kan een licentie dat niet verbieden. Dezelfde daad, maar een ander recht.

Dan twee dure zaken. Nintendo tegen Yuzu: de Switch-emulator zelf was niet het probleem, wel dat hij de sleutels van de console nodig had. Dat werd een schikking van 2,4 miljoen dollar. En Activision kreeg 14,5 miljoen dollar van makers van cheats die de beveiliging omzeilden.

Zie je het patroon? Bijna nooit gaat het om decompileren op zich. Het gaat om een beveiliging omzeilen, een contract dat het verbiedt, of code en bestanden verspreiden. Voor jou als ontwikkelaar betekent dat: je doel en wat je verspreidt bepalen het risico, niet de techniek.""",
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
"""Voor we afronden: vijf vragen die je jezelf stelt voor je aan reverse engineering begint.

Eén: heb ik het recht om dit bestand te onderzoeken? Dat is de voorwaarde die we net zagen: je moet het programma rechtmatig hebben.

Twee: wat is mijn doel, en heb ik er wel reverse engineering voor nodig? Soms is er gewoon documentatie, of kan je het de maker vragen. Dat is sneller, en je loopt geen enkel risico.

Drie: waar doe ik het? Onderzoek je malware, dan doe je dat enkel in een afgesloten virtuele machine, nooit op je eigen laptop.

Vier: wat doe ik met wat ik vind? Vind je een lek, dan meld je het gecoördineerd. Dat betekent: eerst aan de maker, zodat die tijd krijgt om het te herstellen, en pas daarna publiek.

Linksonder zie je dat België daar sinds 15 februari 2023 een wettelijk kader voor heeft. Op de vorige slides zagen we dat inbreken in andermans systeem apart geregeld is, en meestal verboden. Dit is de uitzondering. Vind je een lek in een systeem van iemand anders, dan kan je het melden bij het CCB, het Centrum voor Cybersecurity België, zonder dat je vervolgd wordt. Maar enkel onder strikte voorwaarden: je gaat niet verder dan nodig om het lek aan te tonen, je hebt geen kwaad opzet, je verwittigt de organisatie, en je publiceert niets zonder toestemming van het CCB. Twijfel je, lees dan eerst de regels op de website van het CCB.

En vijf: wie krijgt mijn gegevens te zien? Rechtsonder staat een vraag die nieuw is door de trends van vandaag. Stuur je een programma of je eigen code naar een AI-dienst om het te laten analyseren, dan deel je die gegevens met de aanbieder. Mag dat volgens de licentie, van je werkgever, of van je klant?""",
["1 recht · 2 doel (documentatie?) · 3 plaats (malware: VM) · 4 melden · 5 gegevens (AI)",
 "Gecoördineerd melden: eerst de maker, dan publiek",
 "België sinds 15/02/2023: melden bij het CCB zonder vervolging, onder voorwaarden",
 "AI-dienst = gegevens delen",
 "→ Begrippen"],
    bron='CCB, kader voor het melden van kwetsbaarheden (sinds 15/02/2023; NIS2-wet van 26/04/2024); DLA Piper (06/2023)'))

D.append(slide('begrippen', 'Begrippenlijst',
    grid2(['**Reverse engineering**: een afgewerkt product onderzoeken om te begrijpen hoe het werkt',
           '**Ownership**: in Rust heeft elke waarde één eigenaar',
           '**Option / Result**: Rust zonder null en zonder exceptions',
           '**Disassembler / decompiler**: machinecode → assembly / leesbaardere code',
           '**Statische / dynamische analyse**: zonder / met uitvoeren',
           '**Symbolen / strippen**: namen in een programma / die namen verwijderen',
           '**Threat model**: tegen wie verdedig je, en hoeveel tijd heeft die?',
           '**Obfuscation**: code onleesbaar maken met hetzelfde gedrag',
           '**Virtualisatie**: code omzetten naar een eigen geheime instructieset',
           '**Never trust the client**: beslissingen horen op de server',
           '**Source map**: koppelt geminificeerde code terug aan je originele bestanden',
           '**Patch diffing**: oude en nieuwe versie vergelijken om het gerepareerde lek te vinden',
           '**Anti-debugging**: de app controleert of iemand meekijkt; zelf ook code, dus te omzeilen',
           '**REA**: geeft reverse-engineeringtools aan AI-agents (skill + MCP)',
           '**Controleerbaar ≠ juist**: weten waar iets vandaan komt is geen garantie',
           '**White-box / black-box**: in de code kijken / enkel het gedrag bekijken',
           '**Oracle**: het origineel als scheidsrechter: zelfde invoer, uitvoer vergelijken',
           '**Clean room**: team A beschrijft het gedrag, team B bouwt zonder het origineel te zien'], size=25),
"""Hier staan alle begrippen op een rij. Dit zijn de begrippen die je op het examen moet kunnen uitleggen, telkens met een voorbeeld uit de les.

Let vooral op de paren: disassembler en decompiler, statisch en dynamisch, white-box en black-box. Zorg dat je het verschil kan uitleggen.

En kijk naar de drie begrippen van de laatste trend, want die horen samen. Black-box is hoe je kijkt. Het oracle is hoe je controleert. En clean room is hoe je bewijst dat je niets gekopieerd hebt.""",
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
"""Wat neem je mee uit deze les? Vijf dingen.

Eén. Compileren gooit informatie weg, maar de logica blijft staan. Rust verbergt veel, maar niet alles.

Twee. Alles wat je levert, kan gelezen worden. Zet dus geen geheimen in je app, en neem belangrijke beslissingen op de server.

Drie. Bescherming koopt tijd, geen veiligheid. Denk aan Denuvo.

Vier. AI-agents maken reverse engineering goedkoop. Maar begrijpen is niet hetzelfde als correct doen, en controleerbaar is niet hetzelfde als juist.

Vijf. Nabouwen zonder te kijken mag in Europa. Maar als je zegt dat het clean room is, moet je dat kunnen aantonen.

Wil je zelf oefenen? Het beste legale oefenterrein is je eigen project. Bouw een release en kijk wat je erin terugvindt: namen, paden, misschien zelfs sleutels. Je zal verrast zijn.

En onthoud bij elke bewering drie vragen, of die nu van een tool komt, van een agent, van een GitHub-project of van deze les: wie zegt dit, over welk bestand, en hoe controleer ik het?""",
["1 informatie weg, logica blijft · 2 alles leesbaar: geen geheimen, server beslist · 3 bescherming koopt tijd",
 "4 AI goedkoop, begrijpen ≠ correct · 5 black-box mag, clean room aantonen",
 "Oefen op je eigen build",
 "Wie zegt dit, over welk bestand, hoe controleer ik het?"]))

D.append(slide('vragen', 'Vragen?',
    p('Discussie: als een AI-agent in een week een programma van je concurrent kan nabouwen door enkel te kijken wat het doet, **mag** dat dan? En wat betekent dat voor **jouw** product?', 40)
    + spacer()
    + p('De bronnen staan onderaan elke slide en in de cursustekst.', 32, '#595959'),
"""Dan is er tijd voor vragen.

Eerst een discussievraag. Stel dat een AI-agent in een week een programma van je concurrent kan nabouwen, enkel door te kijken wat het doet. Mag dat?

(Laat even reageren.)

Denk daarbij aan het verschil tussen een idee en code, aan de zaak SAS tegen World Programming, en aan de clean room. En draai het dan om: wat betekent dat voor jouw eigen product? Wat blijft er dan nog geheim?""",
["Discussie: nabouwen met AI, mag dat? En jouw product?",
 "Idee vs code, SAS v. WPL, clean room"]))
