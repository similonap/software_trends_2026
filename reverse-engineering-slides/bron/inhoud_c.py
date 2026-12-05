"""Slides deel C: Trend 1 (AI-agents en REA) en Trend 2 (black-box reverse engineering met AI, clean room,
PhotoCraft, de Rust-ironie). Vereenvoudigde versie; stand van zaken: 5 december 2026.
"""
from helpers import *

C = []

# ------------ Trend 1: AI-agents ------------
C.append(divider('div-ai', 'Trend 1', 'AI-agents als reverse engineers', 'Hoe goed zijn ze echt?',
"""Dan de eerste trend.

Al het gereedschap dat we zagen, vroeg tot voor kort een ervaren mens met jaren oefening. Nu bedienen AI-agents dat gereedschap. Een taalmodel is net goed in wat een klassieke decompiler niet kan: betekenis geven, namen raden, en uitleggen wat een functie doet. Maar hoe goed zijn die agents echt?""",
["Agents bedienen nu het gereedschap",
 "Sterk in betekenis geven",
 "→ Hoe goed zijn ze?"]))

C.append(slide('kb-ai', 'Hoe goed zijn AI-agents?',
    row(card('Mens tegen machine (okt. 2026)', 'De **drie sterkste** modellen scoren even goed als de **beste mensen**, in ± 10 minuten in plaats van meer dan een uur. Zwakkere modellen scoren bijna niets.', size=31),
        card('Hoe ze werken', 'Mensen keren voortdurend **terug** naar code die ze al zagen. Agents **verzamelen** vooral nieuwe code en herlezen zelden.', size=31), gap=28, align='stretch')
    + row(groot_getal('88%', 'van 100 echte lekken **gevonden** door de beste agent', size=104),
          groot_getal('20%', 'omgezet in iets dat **echt werkt** (een exploit)', size=104), gap=48)
    + p('**Begrijpen lukt veel vaker dan correct doen.** Wat een agent zegt, moet je **controleren**.', 36, ROOD),
"""Twee studies uit het najaar van 2026 geven een antwoord.

In de eerste studie, bovenaan, kregen negen AI-modellen dezelfde opgaven als 48 menselijke analisten. De drie sterkste modellen scoorden even goed als de beste mensen, en ze deden het in ongeveer tien minuten in plaats van meer dan een uur. Zwakkere modellen scoorden bijna niets.

Het interessantste is hoe ze werkten. Mensen keren voortdurend terug naar code die ze al gezien hebben. Agents verzamelen vooral nieuwe code, en herlezen zelden wat ze al zagen.

De tweede studie zie je in de twee getallen eronder. Die gaf agents honderd echte beveiligingslekken in programma's zonder broncode. De beste agent vond het lek in 88 procent van de gevallen. Maar er iets mee doen dat echt werkt, een exploit, lukte maar in 20 procent.

De les staat onderaan. Begrijpen lukt veel vaker dan correct doen. Een agent geeft een plausibele uitleg, maar plausibel is niet hetzelfde als juist. Wat een agent zegt, moet je dus controleren. Hoe je dat kan organiseren, zien we straks bij REA.""",
["Sterkste 3 modellen = beste mensen, maar ± 10 min i.p.v. > 1 uur; zwakke bijna 0",
 "Mensen herlezen, agents verzamelen",
 "88% lekken gevonden, 20% werkende exploit",
 "Begrijpen ≠ correct doen → controleren",
 "Examen: waarom begrijpen niet hetzelfde is als correct doen",
 "→ Patches verraden lekken"], kern=True, bron='arXiv 2610.14960 (Humans vs. Machines, 10/2026); arXiv 2611.10723 (CyberBinGym, 11/2026)'))

C.append(slide('kb-patch', 'Patches verraden lekken: update snel',
    flow(card('1. Update', 'De maker repareert een lek en brengt een **update** uit', size=28),
         card('2. Vergelijken', 'Een aanvaller vergelijkt de oude en de nieuwe versie: **patch diffing**, bv. met BinDiff', size=28),
         card('3. Het verschil', 'Die ene nieuwe **controle** wijst precies aan waar het lek zat', size=28),
         rood('4. Aanval', 'Iedereen die **nog niet** updatete, is nu een doelwit', size=28))
    + row(card('Vroeger: werk voor een expert', 'Patch diffing vroeg een ervaren analist. Toch bestaat al lang het gezegde **Patch Tuesday, Exploit Wednesday**.', size=29),
          rood('Nu: AI versnelt het', 'In CyberBinGym (2026) kregen agents echte patches. De beste vond het lek in **88%** van de gevallen, en bouwde in **20%** een werkende aanval.', size=29), gap=28, align='stretch')
    + p('Als gebruiker: **update snel**. Als ontwikkelaar: zorg dat je updates **snel en automatisch** bij je gebruikers komen.', 33, ROOD),
"""Eerst een gevolg dat jullie allemaal raakt, als gebruiker en als ontwikkelaar: patches verraden lekken.

Volg de vier stappen bovenaan. Een maker vindt een lek en brengt een update uit. Goed nieuws, zou je denken. Maar een aanvaller legt de oude en de nieuwe versie naast elkaar. Dat heet patch diffing, en een tool als BinDiff, die we bij het gereedschap zagen, toont precies welke functies veranderd zijn. Vaak is dat één nieuwe controle: is deze lengte niet te groot, is deze gebruiker wel ingelogd. En die controle wijst exact aan waar het lek zat. Vanaf dan is iedereen die nog niet geüpdatet heeft, een doelwit.

Links: vroeger vroeg dat een ervaren analist. Toch kende de sector al lang het gezegde Patch Tuesday, Exploit Wednesday. Op dinsdag brengt Microsoft zijn maandelijkse updates uit, en op woensdag duiken de eerste aanvallen op.

Rechts: en nu doen agents dat werk. Dat is de tweede studie van de vorige slide, CyberBinGym. Agents kregen echte patches, zonder broncode. De beste agent vond het lek in 88 procent van de gevallen, en bouwde in 20 procent meteen een werkende aanval. Twintig procent lijkt weinig, maar het gebeurt automatisch, voor elke patch, en het wordt elk jaar beter.

Wat betekent dat? Als gebruiker: update snel. Het venster tussen een update en de eerste aanval wordt korter. En als ontwikkelaar: zorg dat je updates snel en automatisch bij je gebruikers komen. Een app die je pas maanden later bijwerkt, of een server die je pas bij het volgende onderhoud patcht, is een open deur.""",
["Update → patch diffing (BinDiff) → nieuwe controle wijst het lek aan → wie niet updatete, is doelwit",
 "Patch Tuesday, Exploit Wednesday",
 "CyberBinGym: agents vinden het lek in 88%, werkende aanval in 20%",
 "Gebruiker: update snel. Ontwikkelaar: snelle, automatische updates",
 "Examen: waarom een patch een aanwijzing is",
 "→ REA: gereedschap voor agents"], kern=True, bron='arXiv 2611.10723 (CyberBinGym, 11/2026)'))

C.append(slide('kb-rea', 'REA: gereedschap voor agents',
    flow(card('Jij', 'Een vraag: "waar staat de kortingscode?"', size=30),
         card('AI-agent', 'Leest de **skill**: welke tool voor welk bestand?', size=30),
         groen('REA', 'Geeft de tools aan de agent via **MCP**', size=30),
         card('Bestaande tools', 'Ghidra, Hopper, IDA, JADX doen het **echte** werk', size=30))
    + row(card('De skill', 'Een map met **instructies** in Markdown. Voert zelf niets uit.', size=31),
          card('De MCP-server', 'De **tools** zelf, die een agent kan oproepen. Je kent MCP uit de les over GraphQL.', size=31),
          rood('Misverstand', 'REA **decompileert zelf niets**. Het stuurt andere tools aan.', size=31), gap=28, align='stretch')
    + p('Open source (MIT), sinds april 2026, razend populair. Populair zegt iets over **aandacht**, niet over **kwaliteit**.', 30, '#595959'),
"""REA staat voor Reverse Engineer Anything. Het is een open-sourceproject van dit jaar dat reverse-engineeringtools beschikbaar maakt voor AI-agents.

Bovenaan zie je hoe het werkt. Jij stelt een vraag, bijvoorbeeld: waar staat de kortingscode in dit programma? De agent leest eerst de skill. Dat is een map met instructies die zegt welke tool bij welk bestand hoort, en hoe je iets bewijst. REA geeft de tools aan de agent via MCP. Dat protocol ken je uit de les over GraphQL: zo ontdekt een agent welke tools er zijn, en kan hij ze oproepen. En dan doen de bestaande tools het echte werk: Ghidra, Hopper, IDA en JADX, die je net zag.

Hou de twee onderdelen goed uit elkaar. De skill bestaat uit instructies en voert zelf niets uit. De MCP-server bevat de tools.

En dan het grootste misverstand: REA decompileert zelf niets. Het is een laag tussen de agent en het bestaande gereedschap.

Het project is razend populair op GitHub. Maar populariteit meet aandacht, geen kwaliteit. Of het ook beter werkt, zien we op de volgende slide.""",
["Jij → agent (leest skill) → REA (tools via MCP) → Ghidra/Hopper/IDA/JADX",
 "Skill = instructies; MCP-server = tools",
 "REA decompileert zelf niets",
 "Sterren meten aandacht, geen kwaliteit",
 "Examen: wat REA is, skill vs MCP-server",
 "→ Kan je de agent dan vertrouwen?"], kern=True, bron='github.com/morluto/rea (v7.0.0, 30/11/2026)'))

C.append(slide('kb-evidence', 'Controleerbaar is niet hetzelfde als juist',
    row(col(h3('Elk resultaat van REA zegt erbij:', 34),
            ul(['**Over welk bestand**, exact (een hash)',
                '**Wie** het zegt: welke tool',
                'Is het **gezien**, **berekend** of **vermoed**?',
                'Wat het **niet** bewijst'], size=33), flex='1'),
        col(h3('Werkt een agent beter mét REA?', 34),
            ul(['Onafhankelijke test, **482 runs**: **geen** betere slaagkans, wel **± dubbel zo traag**',
                'Een agent met een kort instructiebestand en gewone commando\'s: **bijna even goed**'], size=33), flex='1'), gap=56)
    + spacer()
    + row(groen('Wat REA wel geeft', 'Je kan **nakijken** waar een bewering vandaan komt.', size=32),
          rood('Wat het niet geeft', 'Een garantie dat de bewering **klopt**. Meer tools ≠ beter resultaat.', size=32), gap=28, align='stretch'),
"""Kan je zo'n agent dan vertrouwen? REA probeert dat op te lossen met wat het evidence noemt: bewijsmateriaal.

Links zie je wat elk resultaat erbij zegt. Over welk bestand het gaat, exact, met een hash: een soort vingerafdruk van het bestand. Welke tool het zegt. Of het iets is dat gezien werd, berekend werd, of enkel vermoed. En wat het niet bewijst.

Dat is waardevol: je kan nakijken waar een bewering vandaan komt. Maar controleerbaar is niet hetzelfde als juist. Een tool kan zich vergissen, en een agent kan een vermoeden opblazen tot een conclusie.

Rechts de nuchtere metingen. Een onafhankelijk team deed 482 runs, met en zonder REA. Met REA lukten de opgaven niet vaker, en het duurde ongeveer dubbel zo lang. Een ander project gaf een agent enkel een kort instructiebestand en gewone commando's, en haalde bijna dezelfde score. Beide metingen zijn klein en gaan over oudere versies. Maar de les is duidelijk: meer tools geven niet vanzelf een beter resultaat.

Onthoud dus: controleerbaar is niet hetzelfde als juist. Dat komt straks bij PhotoCraft nog eens terug.""",
["Evidence: welk bestand (hash), welke tool, gezien/berekend/vermoed, wat het niet bewijst",
 "482 runs: geen betere slaagkans, ± dubbel zo traag; kort instructiebestand bijna even goed",
 "Controleerbaar ≠ juist; meer tools ≠ beter",
 "Examen: controleerbaar ≠ juist, met voorbeeld",
 "→ Waar werken agents wél uitstekend?"], kern=True, bron='REA docs (Evidence); rea-lab en leanrea (GitHub)'))

C.append(slide('case-snowboard', 'Waar agents wél uitblinken: een N64-game',
    row(groot_getal('84 dagen', 'om *Snowboard Kids* (N64) volledig te decompileren, met **4 agents** tegelijk', size=100),
        groot_getal('4,8%', 'van de functies had nog **een mens** nodig', size=100), gap=48)
    + flow(card('Agent', 'Schrijft C-code voor één functie', size=31),
           card('Compiler', 'Compileert en vergelijkt met het origineel, **byte per byte**', size=31),
           groen('Klopt het?', 'Ja: bewaren. Nee: opnieuw, of naar een mens', size=31))
    + row(groen('Waarom werkt het hier?', 'De compiler is een **automatische scheidsrechter**: een poging is juist of fout. Een agent die gokt, wordt meteen betrapt.', size=30),
          rood('Maar', 'Identieke bytes is nog geen **begrip**: veel namen zijn nog nietszeggend.', size=30), gap=28, align='stretch'),
"""Waar werken agents dan wel uitstekend? Denk terug aan de matching decompilation van Mario 64: C-code schrijven die exact dezelfde bytes oplevert als het origineel.

Chris Lewis liet dat werk doen door AI-agents, voor de Nintendo 64-game Snowboard Kids. In het midden zie je de lus. Een agent krijgt één functie en schrijft er C-code voor. De originele compiler compileert die code, en het resultaat wordt byte per byte vergeleken met het origineel. Klopt het, dan wordt het bewaard. Zo niet, dan probeert de agent opnieuw, of gaat de functie naar een mens. Met vier agents tegelijk was de game na 84 dagen volledig gedecompileerd. Slechts 4,8 procent van de functies had nog een mens nodig.

Waarom werkt het hier zo goed, terwijl agents elders vaak falen? Omdat de compiler een automatische scheidsrechter is. Een poging is juist of fout, en de machine controleert dat zelf. Een agent die gokt, wordt meteen betrapt.

Maar identieke bytes is nog geen begrip. Veel namen zijn nog nietszeggend, en een mens moet de betekenis nog geven.

Onthoud dat idee van een automatische scheidsrechter. Het komt terug in de volgende trend.""",
["Agent schrijft functie → compiler vergelijkt byte per byte → bewaren of opnieuw",
 "Snowboard Kids: 84 dagen, 4 agents, 4,8% met mens",
 "Werkt omdat de compiler een automatische scheidsrechter is",
 "Identieke bytes ≠ begrip",
 "→ Wat als iedereen dat kan? decomp.dev"],
    bron='blog.chrislewis.au (27/11/2025, 26/08/2026)', case='Games'))

C.append(slide('case-decompdev', 'decomp.dev stopt: decompileren is geen jarenwerk meer',
    row(lijstkaart('Wat was decomp.dev?',
                   ['Sinds **2024** het centrale overzicht van **matching decompilation**-projecten, met een voortgangsbalk per game',
                    'Vroeger: **jaren** werk per game, met een team van vrijwilligers',
                    'Elke procent voortgang kostte echt mensenwerk'], 'blauw', 28),
        lijstkaart('Wat veranderde in 2026?',
                   ['Begin 2026 kenden de modellen de tools al, maar er was veel **opkuis** en "valsspelen" nodig',
                    'Nieuwere modellen schrijven zelf scripts die **veel varianten** van de code proberen tot de bytes kloppen',
                    'Sneller, goedkoper, en ze houden het **lang** vol'], 'groen', 28),
        lijstkaart('Waarom stopt het?',
                   ['Forks die andermans project met AI **"afmaken"**',
                    'Een race naar **halfwerkende pc-ports**',
                    'De ranglijst werd een **hol cijferspel**. Overzicht en nieuwe projecten: uitgeschakeld'], 'rood', 28), gap=24, align='stretch')
    + p('Decompileren is met AI **bijna triviaal** geworden, mits goede begeleiding en review. Het moeilijke deel is nu niet meer de techniek, maar **kwaliteit, community en recht**.', 32, ROOD),
"""Wat gebeurt er als iedereen kan wat Snowboard Kids deed? Dat zie je bij decomp.dev.

Links: wat was decomp.dev? Sinds 2024 was het de centrale plek voor matching decompilation, de techniek van Mario 64 en Snowboard Kids. Per game zag je een voortgangsbalk: hoeveel procent van de code was al teruggeschreven. Vroeger was dat jaren werk voor een team van vrijwilligers, en elke procent voortgang kostte echt mensenwerk. Die balk zien stijgen was net de motivatie.

In het midden: wat veranderde er in 2026? Volgens de beheerder kenden de AI-modellen begin dit jaar de tools van de community al, zonder dat iemand het hen uitlegde. Maar het resultaat vroeg nog veel opkuis, en soms speelden ze vals: code die wel exact dezelfde bytes oplevert, maar die geen enkele ontwikkelaar ooit zo geschreven zou hebben. De nieuwere modellen gaan veel verder. Ze schrijven zelf kleine scripts die veel varianten van de broncode uitproberen tot de bytes kloppen. Ze zoeken namen op in debuginformatie, ze houden lange taken vol zonder te ontsporen, en ze zijn sneller en goedkoper.

Rechts: waarom stopt decomp.dev dan? Niet omdat AI slecht werkt, maar omdat het zo goed werkt. Mensen forkten projecten van anderen en lieten AI ze afmaken, zonder bij te dragen aan het origineel. Anderen haastten zich om met een half afgewerkte decompilatie een pc-port uit te brengen die maar half werkt. En de ranglijst werd volgens de beheerder een hol cijferspel: tokens verbranden om een getal te laten stijgen. Daarom zijn het overzicht en het toevoegen van nieuwe projecten uitgeschakeld. De bestaande projectpagina's blijven wel online.

Let op de nuance in de rode zin. De beheerder schrijft niet dat AI het probleem is. Met de juiste begeleiding, menselijke input en code review helpt AI enorm. Decompileren is dus bijna triviaal geworden. Het moeilijke deel is nu niet meer de techniek, maar de kwaliteit, de community, en de vraag wat mag. Dat laatste kennen we al van GTA VI.

En dat brengt ons bij de tweede trend: als je zo makkelijk in de code kan kijken, wat als je het helemaal niet meer nodig hebt?""",
["decomp.dev (2024): overzicht van matching-decompilation-projecten, voortgang per game",
 "Vroeger jaren werk; begin 2026 kennen modellen de tools, maar opkuis en valsspelen",
 "Nieuwere modellen: scripts die varianten proberen, lang volhouden, goedkoper",
 "Stopt door hostile forks, haastige pc-ports, hol cijferspel",
 "Bijna triviaal mits begeleiding; moeilijk is nu kwaliteit, community, recht",
 "→ Trend 2: black-box"],
    bron='decomp.dev, "Sunsetting decomp.dev" (geraadpleegd 05/12/2026)', case='Games'))

# ------------ Trend 2: black-box ------------
C.append(divider('div-blackbox', 'Trend 2', 'Black-box reverse engineering met AI', 'Kan je een programma nabouwen zonder erin te kijken?',
"""De tweede trend draait alles om. Tot nu toe keken we bijna altijd in het programma. Maar wat als je nooit naar binnen kijkt? Je bekijkt enkel wat het programma doet, en een AI-agent bouwt het dan na.

Dat is geen theorie meer. Eind september 2026 verscheen PhotoCraft: een Photoshop-kloon in Rust, grotendeels geschreven door AI-agents. We bekijken eerst twee begrippen, black-box en clean room. Dan bekijken we PhotoCraft, met een kritische blik. En we eindigen met een ironie over Rust.""",
["Niet in het programma kijken, enkel gedrag bekijken",
 "Case: PhotoCraft (okt. 2026)",
 "→ White-box of black-box?"]))

C.append(slide('kb-blackbox', 'White-box of black-box?',
    tabel(['', 'White-box', 'Black-box'],
          [['Waar kijk je naar?', 'De **code** zelf', 'Enkel het **gedrag**: wat gaat erin, wat komt eruit?'],
           ['Wat leer je?', '**Hoe** het werkt', '**Wat** het doet'],
           ['Voorbeelden', 'Diablo, Mario 64, Snowboard Kids', 'Ruffle, Wine, PhotoCraft'],
           ['Mag het in de EU?', 'Decompileren: enkel **strikt**', 'Observeren en testen: **ja**']], [24, 36, 40], 32)
    + h3('Het origineel is de scheidsrechter (oracle)', 34)
    + flow(card('1. Invoer', 'Een bestand, een klik', size=29),
           card('2. Beide uitvoeren', 'Origineel **en** nabouw', size=29),
           card('3. Vergelijken', 'Pixels, tekst, bytes', size=29),
           rood('4. Verschil?', 'Een bug in de nabouw', size=29)),
"""Er zijn twee manieren om een programma te onderzoeken.

Tot nu toe deden we vooral white-box: je kijkt in de code zelf, en zo leer je hoe het werkt. Diablo, Mario 64 en Snowboard Kids waren allemaal white-box.

Black-box is het omgekeerde. Je kijkt nooit naar binnen. Je geeft het programma invoer en kijkt wat eruit komt. Zo leer je wat het doet, maar niet hoe. Ruffle en Wine werken zo, en PhotoCraft ook.

Juridisch is het verschil groot. Decompileren mag in Europa enkel onder strikte voorwaarden. Maar een programma dat je rechtmatig gebruikt observeren en testen, dat mag altijd, en geen licentie kan dat verbieden. Daarom kiezen nabouwprojecten bijna altijd voor black-box.

Onderaan staat het belangrijkste idee: het origineel is de scheidsrechter. In het Engels heet dat een oracle. Je maakt een invoer, je voert die uit in het origineel en in je nabouw, en je vergelijkt de uitvoer. Is er een verschil, dan heb je een bug in je nabouw gevonden. Dat deed Ruffle met Flash. En bij Snowboard Kids speelde de compiler die rol.

En hier komt AI binnen. Die lus is saai en eindeloos, en je kan ze automatisch controleren. Dat is precies het soort werk waar agents goed in zijn.""",
["White-box: in de code → hoe; black-box: enkel gedrag → wat",
 "EU: decompileren strikt; observeren en testen mag altijd",
 "Oracle: origineel en nabouw dezelfde invoer geven en vergelijken",
 "Saaie, controleerbare lus → ideaal voor agents",
 "Examen: white-box vs black-box, oracle",
 "→ Clean room"], kern=True, bron='Richtlijn 2009/24/EG art. 5(3), 6'))

C.append(slide('kb-cleanroom', 'Clean room: twee teams en een muur',
    flow(rood('Team A', 'Bestudeert het origineel. Schrijft een **beschrijving** van het gedrag, **zonder code**.', size=30),
         card('De muur', 'Iemand controleert dat er geen code of namen doorsijpelen.', size=30, fill='#FFF2CC', border='#BF9000', tc='#7F6000'),
         groen('Team B', 'Heeft het origineel **nooit gezien**. Bouwt enkel met de beschrijving.', size=30))
    + p('Waarom? Auteursrecht beschermt de **code**, niet het **idee**. Team B kan **bewijzen** dat het niets kopieerde. Zo ontstonden in 1984 de eerste **IBM-compatibele pc\'s**.', 31)
    + h3('Met AI-agents als teams: drie nieuwe vragen', 34)
    + row(rood('1. Het geheugen', 'Zat de originele code in de **trainingsdata** van het model?', size=29),
          rood('2. De muur', 'Wie controleert dat een agent zich aan de regels hield? Een **verklaring** is geen bewijs.', size=29),
          rood('3. De grens', 'Is een bestand in de **installatiemap** lezen nog observeren?', size=29), gap=24, align='stretch'),
"""Black-box zegt hoe je kijkt. Clean room zegt hoe je een team organiseert, zodat je achteraf kan bewijzen dat je niets gekopieerd hebt.

Bovenaan zie je twee teams met een muur ertussen. Team A bestudeert het origineel en schrijft een beschrijving van het gedrag, zonder code. In het midden controleert iemand, vaak een jurist, dat er geen code of namen doorsijpelen. En team B heeft het origineel nooit gezien. Het bouwt enkel met die beschrijving.

Waarom al die moeite? Auteursrecht beschermt de code, niet het idee. Wordt team B beschuldigd van kopiëren, dan kan het aantonen dat het de code nooit gezien heeft. In 1984 bouwde het bedrijf Phoenix op die manier een BIOS die werkte zoals die van IBM. Dat maakte de IBM-compatibele pc's mogelijk, de voorouders van je laptop.

En wat als de twee teams AI-agents zijn? Dan komen er drie nieuwe vragen bij. Die vragen zijn examenstof.

Eén: het geheugen. Een taalmodel is getraind op een groot deel van het internet. Zat daar de originele code in, of gelekte code? Dan was team B nooit echt schoon.

Twee: de muur. Bij mensen zijn er aparte kantoren en getuigen. Maar wie controleert dat een agent zich aan de regels gehouden heeft? Dat een project zegt dat het clean room werkt, bewijst niets.

Drie: de grens. Een venster bekijken is observeren. Maar een bestand openen in de installatiemap van het programma? Dan wordt de grens tussen black-box en white-box vaag.

Laten we kijken hoe PhotoCraft daarmee omgaat.""",
["Team A beschrijft gedrag zonder code → muur → Team B bouwt, zag origineel nooit",
 "Auteursrecht: code, niet idee; Phoenix 1984 → IBM-compatibele pc's",
 "Met agents: 1 trainingsdata, 2 wie controleert de muur, 3 waar stopt observeren",
 "Clean room = aantoonbaar proces",
 "Examen: de twee teams, waarom, en de drie vragen met AI",
 "→ Case: PhotoCraft"], kern=True, bron='en.wikipedia.org/wiki/Clean-room_design (Phoenix, 1984)'))

C.append(slide('case-photocraft', 'PhotoCraft: Photoshop nagebouwd door agents',
    tijdlijn([('30/09/2026', 'Eerste commit: Photoshop, "rebuilt in pure **Rust**"'),
              ('okt 2026', 'Ook klonen van zes andere Adobe-programma\'s. Maker: "**Software is over.**"'),
              ('05/12/2026', '**83.000** sterren, **20.500** commits, **650+** bijdragers')], size=28)
    + row(groot_getal('~8', 'AI-agents tegelijk aan het werk (volgens het project)', size=100),
          groot_getal('~45%', 'klaar voor **echt werk**, volgens hun eigen meting', size=100), gap=48)
    + p('Gratis en open source. De makers noemen het zelf **early alpha**.', 32)
    + p('Eric S. Raymond: "**The end of software secrecy** is almost upon us."', 32, ROOD),
"""Dan de case. Op 30 september 2026 verscheen de eerste commit van PhotoCraft: Photoshop, herbouwd in pure Rust, en volgens de makers met een clean room. Achter het project zit Brandon Thomas van ArtCraft. Binnen enkele weken volgden klonen van zes andere Adobe-programma's, zoals Illustrator en Premiere. De samenvatting van de maker ging viraal: software is over.

Hoe deden ze dat? Volgens het project met ongeveer acht AI-agents tegelijk. Vandaag, 5 december, heeft het 83.000 sterren op GitHub, meer dan 20.000 commits en meer dan 650 bijdragers. En dat in twee maanden.

Hoe goed is het? De makers zijn eerlijk. Volgens hun eigen meting is het voor ongeveer 45 procent klaar voor dagelijks professioneel werk. Ze noemen het zelf early alpha.

Onderaan een reactie van Eric Raymond, een van de grondleggers van de open-sourcebeweging. Raymond tweette: het einde van softwaregeheimhouding is nabij. De redenering: als agents elk programma kunnen nabouwen door enkel te kijken wat het doet, wat blijft er dan nog geheim? Volgens Raymond enkel software die op een server draait.

De vraag voor de volgende slide: hoe organiseer je een clean room met agents? En is het wel echt clean room?""",
["30/09/2026; zeven Adobe-klonen; 'Software is over' (Brandon Thomas)",
 "~8 agents tegelijk (projectclaim); 83k sterren, 650+ bijdragers in 2 maanden",
 "Eigen meting: ~45% klaar voor echt werk; early alpha",
 "ESR: 'the end of software secrecy'",
 "→ Hoe zit hun clean room in elkaar?"],
    bron='github.com/storytold/photocraft (README, docs/target-app-parity.md); x.com/esrtweet (05/10/2026)', case='Adobe'))

C.append(slide('case-photocraft-muur', 'De muur van PhotoCraft, en de barsten erin',
    row(lijstkaart('Observer-agent: bedient Photoshop',
                   ['Schrijft **enkel** een beschrijving van het gedrag',
                    'Kijkt enkel naar het **venster**',
                    'Leest **niets** uit de installatie'], 'rood', size=29),
        pijl(),
        lijstkaart('Implementer-agent: schrijft de code',
                   ['Mag Photoshop **niet** gebruiken',
                    'Werkt met de beschrijving en **publieke** documentatie',
                    'Mag **geen** onthouden kennis van het model gebruiken'], 'groen', size=29), gap=24, align='stretch')
    + row(groen('Slimme scheidsrechter', 'Elke PSD bevat het beeld zoals **Photoshop zelf** het berekende. Klopt hun versie? 145 van 258 testbestanden.', size=29),
          rood('Maar: hun eigen documenten', 'Om hun voortgang te meten, lazen ze bestanden uit de **installatie** van Photoshop. De Observer mag dat net niet.', size=29),
          rood('En de buitenwereld', 'Geen bewijs dat de regels geschonden zijn, maar ook **niet gedocumenteerd** dat ze gevolgd zijn.', size=29), gap=24, align='stretch')
    + p('Hun eigen regel: "A statement that code is clean-room is **not evidence**."', 33, ROOD),
"""Hoe organiseert PhotoCraft die clean room? Met twee soorten agents. En één agent mag nooit beide rollen hebben.

Links de Observer. Die bedient Photoshop en schrijft enkel een beschrijving van wat er gebeurt. De Observer kijkt alleen naar het venster en leest niets uit de installatiemap. Rechts de Implementer. Die schrijft de code, maar mag Photoshop niet gebruiken. De Implementer werkt met de beschrijving en met publieke documentatie. En, als antwoord op de eerste vraag van daarnet: die agent mag geen onthouden kennis van het model gebruiken over hoe Photoshop vanbinnen werkt.

Linksonder het slimste stuk: de scheidsrechter. Een PSD-bestand bevat naast de lagen ook het eindbeeld, zoals Photoshop het zelf berekend heeft. Elke PSD is dus een gratis test. Je laat PhotoCraft de lagen samenstellen en vergelijkt het resultaat met het beeld van Photoshop. Op hun testbestanden klopt dat voor 145 van de 258.

Maar dan de barsten. Uit hun eigen documenten blijkt dat ze, om hun voortgang te meten, bestanden uit de installatie van Photoshop gelezen hebben, zoals de lijst met sneltoetsen. Ze zeggen erbij dat dat enkel diende om te meten. Maar dat is net wat de Observer niet mag. Dat is de derde vraag: waar stopt observeren?

En wat zegt de buitenwereld? Een adviesbureau zocht het uit en schreef het eerlijkst: ik vond de scheiding niet gedocumenteerd, maar ook geen bewijs dat ze geschonden werd.

Hun eigen regel vat het mooi samen: zeggen dat code clean room is, is geen bewijs. Clean room is een proces dat je moet kunnen aantonen, geen badge in een README.""",
["Observer: bedient Photoshop, enkel beschrijving, niets uit installatie",
 "Implementer: geen Photoshop, publieke docs, geen onthouden kennis",
 "Oracle: PSD bevat Photoshops eigen beeld → 145/258",
 "Barst: installatie gelezen om te meten ↔ eigen Observer-regel",
 "IQ Source: niet gedocumenteerd, maar geen bewijs van schending",
 "'A statement that code is clean-room is not evidence'",
 "→ En waarom alles in Rust?"],
    bron='github.com/storytold/craft-contrib (standards/clean-room.md); photocraft docs/; iqsource.ai (15/10/2026)', case='Adobe'))

C.append(slide('case-rust-ironie', 'De ironie van "alles herschrijven in Rust"',
    row(col(img('tweet-rust.jpg', hoog=640, rand=True),
            p('Satire, maar met echte cijfers.', 24, '#7F7F7F'), flex='none', gap=10),
        col(card('De ironie', 'Ruffle, PhotoCraft: de klonen van gereverse-engineerde software zijn in **Rust**, de taal die zelf het **moeilijkst** te reverse engineeren is.', size=30),
            card('Bun: van Zig naar Rust, door Claude', 'Mei 2026, ± 1 miljoen regels. Kritiek: oude **tests aangepast** zodat ze slagen.', size=30),
            card('Ubuntu 25.10', 'Het nieuwe Rust-commando `date` had een fout. Gevolg: **automatische updates** werkten niet meer.', size=30),
            rood('De les', 'Een rewrite is black-box reverse engineering van je **eigen** oude versie. De tests zijn je scheidsrechter. Pas je ze aan, dan gooi je je **oracle** weg.', size=30)), gap=40),
"""Even iets luchtigers, maar wel met een les.

Links zie je een tweet die rondging: Go herschreven in Rust. Nul procent sneller, honderd procent meer Rust. Het is satire, maar volgens de tweet gingen er wel echt meer dan zeven miljard tokens naartoe.

Waarom is dat grappig? Kijk eens terug naar deze les. Ruffle: Rust. PhotoCraft: Rust. De klonen van software die gereverse-engineerd werd, zijn geschreven in de taal die, zoals we in deel drie zagen, zelf het moeilijkst te reverse engineeren is.

Rechts twee echte verhalen. Bun, de JavaScript-runtime, werd in mei 2026 door Claude omgezet van Zig naar Rust: ongeveer een miljoen regels code. De kritiek: sommige oude tests werden aangepast tot de nieuwe versie ze haalde. En Ubuntu verving in versie 25.10 klassieke commando's door Rust-versies. Het nieuwe date-commando had een fout, waardoor automatische updates niet meer werkten. Geheugenveilig is dus niet hetzelfde als correct.

De les past perfect bij deze trend. Elke rewrite is black-box reverse engineering van je eigen oude versie. Je moet al het gedrag nabouwen, ook de rare kantjes waar iemand op rekent. Je tests zijn je scheidsrechter. Pas je ze aan tot de nieuwe versie slaagt, dan gooi je je oracle weg, en heb je geen bewijs meer dat de nieuwe versie hetzelfde doet.""",
["Tweet: 'Go rewritten in Rust. 0% faster. 100% more Rust.' (satire)",
 "Ironie: klonen in Rust, en Rust is zelf het moeilijkst te reversen",
 "Bun Zig → Rust door Claude (05/2026): tests aangepast",
 "Ubuntu 25.10: Rust-date brak automatische updates; geheugenveilig ≠ correct",
 "Rewrite = black-box RE van je eigen voorganger; tests = oracle",
 "→ Wat mag?"],
    bron='x.com/Tmeister; heise.de (15/05/2026); omgubuntu.co.uk (10/2025)', case='Rust'))
