"""Slides deel C: Trend 1 (AI-agents en REA) en Trend 2 (black-box reverse engineering met AI, clean room,
PhotoCraft, de Rust-ironie). Vereenvoudigde versie; stand van zaken: 5 december 2026.
"""
from helpers import *

C = []

# ------------ Trend 1: AI-agents ------------
C.append(divider('div-ai', 'Trend 1', 'AI-agents als reverse engineers', 'Hoe goed zijn ze echt?',
"""De eerste trend: AI-agents als reverse engineers.

Gereedschap zoals Ghidra vroeg tot voor kort jaren oefening. Nu bedient een agent het: een taalmodel dat zelf tools oproept en stap voor stap een taak afwerkt. Zo'n model kan net wat een decompiler niet kan: betekenis geven, namen raden, uitleggen wat een functie doet.

Maar hoe goed zijn die agents echt?""",
["Agents bedienen nu het gereedschap",
 "Sterk in betekenis geven",
 "→ Hoe goed zijn ze?"]))

C.append(slide('kb-ai', 'Hoe goed zijn AI-agents?',
    row(card('Mens tegen machine (okt. 2026)', 'De **drie sterkste** modellen scoren even goed als de **beste mensen**, in ± 10 minuten in plaats van meer dan een uur. Zwakkere modellen scoren bijna niets.', size=31),
        card('Hoe ze werken', 'Mensen keren voortdurend **terug** naar code die ze al zagen. Agents **verzamelen** vooral nieuwe code en herlezen zelden.', size=31), gap=28, align='stretch')
    + row(groot_getal('88%', 'van 100 echte lekken **gevonden** door de beste agent', size=104),
          groot_getal('20%', 'omgezet in iets dat **echt werkt** (een exploit)', size=104), gap=48)
    + p('**Begrijpen lukt veel vaker dan correct doen.** Wat een agent zegt, moet je **controleren**.', 36, ROOD),
"""Twee studies uit het najaar van 2026. Bovenaan Humans versus Machines, oktober 2026: negen AI-modellen tegen 48 professionele analisten. De drie sterkste modellen scoorden zoals de tien beste mensen, in ongeveer tien minuten in plaats van meer dan een uur. Zwakkere modellen scoorden bijna niets. Mensen herlezen voortdurend, agents verzamelen vooral nieuwe code.

Dan CyberBinGym, november 2026: honderd echte lekken, enkel het gecompileerde programma. De beste agent vond het lek in 88%, maar een werkende exploit, code die het lek echt misbruikt, lukte maar in 20%.

De les in het rood: begrijpen lukt veel vaker dan correct doen. Plausibel is niet juist, dus je controleert wat een agent zegt. Dat moet je kunnen uitleggen.

Hoe je dat organiseert, zien we bij REA. Eerst een gevolg van die 88%.""",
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
"""Patches verraden lekken. Bovenaan: een maker herstelt een lek met een update, en een aanvaller legt oude en nieuwe versie naast elkaar. Patch diffing is git diff op gecompileerde code: BinDiff toont welke functies veranderden, vaak één nieuwe controle, en die wijst het lek aan. Wie niet updatet, is een doelwit.

Linksonder: vroeger vroeg dat een ervaren analist, en toch gold al Patch Tuesday, Exploit Wednesday: dinsdag de maandelijkse updates van Microsoft, woensdag de eerste aanvallen.

Rechtsonder: nu doen agents dat. In CyberBinGym vond de beste agent het lek in 88% en bouwde in 20% meteen een aanval. Automatisch, voor elke patch, en elk jaar beter.

Dus: als gebruiker update je snel, als ontwikkelaar laat je updates snel en automatisch uitrollen. Een server die je pas bij het volgende onderhoud patcht, is een open deur.""",
["Update → patch diffing (BinDiff) → nieuwe controle wijst het lek aan → wie niet updatete, is doelwit",
 "Patch Tuesday, Exploit Wednesday",
 "CyberBinGym: agents vinden het lek in 88%, werkende aanval in 20%",
 "Gebruiker: update snel. Ontwikkelaar: snelle, automatische updates",
 "Examen: waarom een patch een aanwijzing is",
 "→ Post-quantum: AI en de crypto van vandaag"], kern=True, bron='arXiv 2611.10723 (CyberBinGym, 11/2026)'))

C.append(slide('kb-pqc', 'Post-quantum: vandaag versleuteld, morgen gelezen',
    row(col(lijstkaart('Het probleem', ['**RSA** en **elliptische curves** (sleutels uitwisselen, handtekeningen) breken met een grote **quantumcomputer**',
                                        '**Harvest now, decrypt later**: wie nu versleuteld verkeer opslaat, leest het later',
                                        'Symmetrische encryptie zoals **AES-256** blijft veilig'], 'rood', 25),
            lijstkaart('De oplossing', ['Nieuwe NIST-standaarden (2024): **ML-KEM** om sleutels uit te wisselen, **ML-DSA** voor handtekeningen',
                                        '**Hybride** in TLS: X25519 + ML-KEM. Breekt er één, dan houdt de andere stand',
                                        'Chrome, Cloudflare en rustls doen dat al standaard'], 'groen', 25), gap=16),
        col(card('Nieuws: 2 december 2026', 'De NSA vraagt de overstap **onmiddellijk** te versnellen. Aanleiding: AI-bedrijven meldden "ontdekkingen" die **sommige** cryptografie raken. Welke, werd niet gezegd.', size=25),
            card('Hoe erg is het?', 'Officieel: "geen onmiddellijke en wijdverspreide dreiging". Experts lezen het verschillend, van "ga uit van RSA en elliptische curves" tot "RSA is niet gebroken".', size=25),
            card('En in Europa?', 'Elke lidstaat begint tegen **eind 2026**. Kritieke infrastructuur moet over zijn tegen **eind 2030**.', size=25), gap=16), gap=36, align='stretch')
    + p('**Crypto-agility**: weet **welke** crypto je gebruikt, en zorg dat je ze met een gewone update kan **vervangen**.', 30, ROOD),
"""Begin december 2026 in het nieuws: post-quantum cryptografie. HTTPS gebruikt RSA of elliptische curves om een sleutel af te spreken en voor handtekeningen, het bewijs dat je echt met die server praat. Dat is asymmetrische cryptografie, met een publieke en een private sleutel. Een grote quantumcomputer, een computer die rekent met quantumtoestanden, kan die breken, linksboven. Die bestaat nog niet, maar met harvest now, decrypt later slaat een aanvaller nu medische gegevens op en leest ze over tien jaar. Symmetrische encryptie zoals AES-256, met één gedeelde sleutel, blijft veilig.

Linksonder: NIST, het Amerikaanse standaardeninstituut, publiceerde in 2024 ML-KEM voor sleutels en ML-DSA voor handtekeningen. In TLS, het protocol achter HTTPS, gebruik je ML-KEM hybride naast de klassieke X25519, als twee sloten op je deur. Chrome, Cloudflare en rustls, een TLS-bibliotheek in Rust, doen dat standaard.

Rechtsboven: op 2 december 2026 vroeg de NSA om onmiddellijk te versnellen, nadat AI-bedrijven ontdekkingen meldden die sommige cryptografie raken. Welke is onbekend, officieel is er geen wijdverspreide dreiging. Europa, rechtsonder: lidstaten beginnen eind 2026, kritieke infrastructuur is over eind 2030.

In rood: crypto-agility, cryptografie vervangen met een gewone update. Wat gebruikte jouw laatste project? (Laat even nadenken.) Harvest now, decrypt later moet je kunnen uitleggen.""",
["RSA en elliptische curves breken met een grote quantumcomputer (bestaat nog niet)",
 "Harvest now, decrypt later: nu opslaan, later lezen; AES-256 blijft veilig",
 "NIST 2024: ML-KEM, ML-DSA; hybride in TLS (X25519 + ML-KEM)",
 "02/12/2026 NSA: onmiddellijk versnellen, na meldingen van AI-bedrijven; officieel geen acute dreiging",
 "EU: start eind 2026, kritieke infrastructuur eind 2030",
 "Crypto-agility: weten wat je gebruikt, kunnen vervangen",
 "Examen: harvest now, decrypt later en waarom je nu al overstapt",
 "→ Case: Rust en post-quantum"], kern=True,
    bron='NSA-advies (02/12/2026), via Breaking Defense en The Quantum Insider; NIST FIPS 203/204 (08/2024); Europese Commissie, PQC-roadmap (06/2025)'))

C.append(slide('case-pqc-rust', 'Rust en post-quantum: wat zit er in jouw dependencies?',
    tijdlijn([('05/2025', '**rustls** kiest standaard post-quantum'),
              ('08/2025', '**cargo** 1.89 ook (niet op Windows)'),
              ('02/12/2026', 'Het NSA-advies'),
              ('03/12/2026', 'rustls 0.23.48: **altijd** post-quantum als het kan'),
              ('04/12/2026', '**crates.io** volgt')], 24)
    + row(col(rood('De valkuil', 'Veel crates zetten `default-features = false`. Zo viel de feature `prefer-post-quantum` **stil** weg, zonder dat iemand het merkte.', size=27),
              rood('ring: geen post-quantum', 'Een populaire crypto-crate **zonder** post-quantum. Advies van de Rust Foundation: stap over.', size=27), gap=20),
          col(code('''# je eigen project: wie gebruikt ring?
cargo tree -i ring

# een binary die je kreeg (deel 3)
strings app | grep -o 'ring-0\\.[0-9.]*' | sort -u''', 'bash', 25),
              groen('Rust verraadt zijn crates', 'Crate-namen en versies staan in de binary. Handig voor een aanvaller, maar ook voor een **audit**.', size=27), gap=20, flex='1.3'), gap=36, align='stretch'),
"""De Rust Foundation schreef op 4 december 2026 hoe zo'n overstap eruitziet. Een crate is een Rust-bibliotheek, cargo de bouwtool zoals npm, crates.io de centrale plaats.

Bovenaan: rustls kiest sinds mei 2025 standaard post-quantum, cargo sinds augustus 2025 vanaf 1.89, behalve op Windows. Na het NSA-advies kwam op 3 december rustls 0.23.48, altijd post-quantum als de andere kant het kan, en op 4 december crates.io.

Linksonder de valkuil. Features zijn optionele onderdelen van een crate die je aan- of uitzet. Wie met default-features = false de standaardfeatures uitzet, verliest stil ook prefer-post-quantum. En ring ondersteunt geen post-quantum: overstappen, raadt de Foundation aan. Rechts: cargo tree -i toont wie ring binnentrekt. Enkel een binary? Rust verraadt zijn crates, dus strings, een commando dat alle leesbare teksten uit een bestand haalt, plus grep op ring en een versienummer.

In het groen: wat een aanvaller helpt, helpt jou controleren. Reverse engineering is ook een auditinstrument.""",
["rustls standaard PQ sinds 05/2025; cargo 1.89 (niet Windows)",
 "Na NSA-advies: rustls 0.23.48 (03/12), crates.io (04/12)",
 "Valkuil: default-features = false → prefer-post-quantum stil weg",
 "ring: geen PQ → overstappen",
 "cargo tree -i ring; strings op een binary (Rust verraadt crates)",
 "RE als auditinstrument",
 "→ REA: gereedschap voor agents"],
    bron='Rust Foundation, "Rust, Post-Quantum Cryptography, and You" (04/12/2026, bijgewerkt 05/12/2026)', case='Rust'))

C.append(slide('kb-rea', 'REA: gereedschap voor agents',
    flow(card('Jij', 'Een vraag: "waar staat de kortingscode?"', size=30),
         card('AI-agent', 'Leest de **skill**: welke tool voor welk bestand?', size=30),
         groen('REA', 'Geeft de tools aan de agent via **MCP**', size=30),
         card('Bestaande tools', 'Ghidra, Hopper, IDA, JADX doen het **echte** werk', size=30))
    + row(card('De skill', 'Een map met **instructies** in Markdown. Voert zelf niets uit.', size=31),
          card('De MCP-server', 'De **tools** zelf, die een agent kan oproepen. Je kent MCP uit de les over GraphQL.', size=31),
          rood('Misverstand', 'REA **decompileert zelf niets**. Het stuurt andere tools aan.', size=31), gap=28, align='stretch')
    + p('Open source (MIT), sinds april 2026, razend populair. Populair zegt iets over **aandacht**, niet over **kwaliteit**.', 30, '#595959'),
"""REA, Reverse Engineer Anything, is een open-sourceproject uit april 2026 dat reverse-engineeringtools beschikbaar maakt voor agents.

Bovenaan: je vraagt waar de kortingscode staat. De agent leest eerst de skill, Markdown-instructies over welke tool bij welk bestand hoort en hoe je iets bewijst: een handleiding voor een nieuwe collega. REA geeft de tools via MCP, bekend uit de les over GraphQL, en Ghidra, Hopper, IDA en JADX doen het echte werk.

In het midden: de skill voert niets uit, de MCP-server bevat de tools die wel iets doen. Dat verschil moet je kunnen uitleggen. Rechts: REA decompileert zelf niets, het is een laag ertussen.

Onderaan: MIT-licentie en razend populair op GitHub, maar populariteit meet aandacht, geen kwaliteit. Of het beter werkt, zien we op de volgende slide.""",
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
"""Kan je een agent vertrouwen? REA geeft evidence bij elk resultaat, links: welk bestand, met een hash, een vingerafdruk die volledig verandert bij één andere byte. Welke tool. Gezien, berekend of vermoed. En wat het niet bewijst.

In het groen: je kan nakijken waar een bewering vandaan komt. Rechtsonder: controleerbaar is niet juist. Een tool vergist zich, een agent blaast een vermoeden op tot conclusie.

Rechtsboven: een onafhankelijk team deed 482 runs met en zonder REA. Met REA lukte het niet vaker en duurde het ongeveer dubbel zo lang. Een ander project haalde met een kort instructiebestand en gewone commando's bijna dezelfde score. Klein en over oudere versies, maar meer tools geven niet vanzelf een beter resultaat.

Dat leg je op het examen uit met een voorbeeld, en deze metingen zijn er een goed. Het komt terug bij PhotoCraft.""",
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
"""Waar blinken agents wel uit? Matching decompilation zoals bij Mario 64: C-code die met de originele compiler exact dezelfde bytes geeft.

Chris Lewis liet agents dat doen voor de Nintendo 64-game Snowboard Kids. De lus in het midden: C-code voor één functie, compileren, byte per byte vergelijken. Klopt het, bewaren, anders opnieuw of naar een mens. Bovenaan: met vier agents was de game na 84 dagen volledig gedecompileerd, en slechts 4,8% van de functies had een mens nodig.

Linksonder waarom: de compiler is een automatische scheidsrechter. Een gokkende agent wordt meteen betrapt, terwijl in de studies niemand een plausibele uitleg automatisch kon nakijken. Rechtsonder: identieke bytes is geen begrip, veel namen zeggen niets en een mens moet de betekenis geven.

Onthoud die automatische scheidsrechter: hij komt terug in de volgende trend.""",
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
"""Wat als iedereen kan wat Snowboard Kids deed? Kijk naar decomp.dev: sinds 2024 de plek voor matching decompilation, met per game een voortgangsbalk. Jaren vrijwilligerswerk, en die stijgende balk was de motivatie.

Midden: begin 2026 kenden modellen de communitytools al, maar vroegen opkuis en speelden soms vals, met code die niemand zo zou schrijven. Nieuwere modellen testen met eigen scripts varianten tot de bytes kloppen, zoeken namen in debuginformatie en zijn sneller en goedkoper.

Rechts: het stopt omdat AI zo goed werkt. Forks werden door AI afgemaakt zonder bij te dragen, halfwerkende pc-ports verschenen, en de ranglijst werd een hol cijferspel van verbrande tokens, de eenheden waarin je betaalt voor een AI-model. Overzicht en nieuwe projecten zijn uit, bestaande pagina's blijven.

In rood: met begeleiding, menselijke input en code review helpt AI enorm. Decompileren is bijna triviaal, het moeilijke is kwaliteit, community en wat mag, zoals bij GTA VI. En wat als je niet meer in de code hoeft te kijken?""",
["decomp.dev (2024): overzicht van matching-decompilation-projecten, voortgang per game",
 "Vroeger jaren werk; begin 2026 kennen modellen de tools, maar opkuis en valsspelen",
 "Nieuwere modellen: scripts die varianten proberen, lang volhouden, goedkoper",
 "Stopt door hostile forks, haastige pc-ports, hol cijferspel",
 "Bijna triviaal mits begeleiding; moeilijk is nu kwaliteit, community, recht",
 "→ Trend 2: black-box"],
    bron='decomp.dev, "Sunsetting decomp.dev" (geraadpleegd 05/12/2026)', case='Games'))

# ------------ Trend 2: black-box ------------
C.append(divider('div-blackbox', 'Trend 2', 'Black-box reverse engineering met AI', 'Kan je een programma nabouwen zonder erin te kijken?',
"""De tweede trend draait alles om: nooit naar binnen kijken, enkel bekijken wat het programma doet, en een AI-agent bouwt het na.

Eind september 2026 verscheen PhotoCraft, een Photoshop-kloon in Rust, grotendeels door agents geschreven. Eerst black-box en clean room, dan PhotoCraft kritisch bekeken, en een ironie over Rust.""",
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
"""In de tabel twee manieren. White-box: in de code kijken, zoals bij Diablo, Mario 64 en Snowboard Kids. Black-box is een drankautomaat: munt erin, blikje eruit, de binnenkant zie je niet. Je leert wat, niet hoe, zoals Ruffle, Wine en PhotoCraft.

Laatste rij: decompileren mag in Europa enkel strikt, maar een programma dat je rechtmatig gebruikt observeren en testen mag altijd, en geen licentie verbiedt dat. Daarom kiezen nabouwprojecten black-box.

Onderaan het kernidee: het origineel is de scheidsrechter, het oracle. Dezelfde invoer in origineel en nabouw, pixels, tekst of bytes vergelijken, en elk verschil is een bug. Zo deed Ruffle het, bij Snowboard Kids was het de compiler. Een unit test, maar het origineel geeft het verwachte resultaat.

Die lus is saai, eindeloos en automatisch te controleren: ideaal voor agents.""",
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
"""Clean room organiseert een team zodat je kan bewijzen dat je niets kopieerde. Bovenaan: team A beschrijft het gedrag van het origineel zonder code. De muur, vaak een jurist, houdt code en namen tegen. Team B zag het origineel nooit en bouwt met die beschrijving.

Auteursrecht beschermt code, niet het idee: een detective die een moord oplost is van niemand, de tekst van het boek wel. In 1984 bouwde het bedrijf Phoenix zo een BIOS, het programmaatje dat een pc opstart, zoals die van IBM: de start van IBM-compatibele pc's.

Met AI-agents komen drie vragen, in rood, en die zijn examenstof. Geheugen: zat originele of gelekte code in de trainingsdata, dan was team B nooit schoon. De muur: wie controleert de agent? Clean room claimen bewijst niets. De grens: een venster bekijken is observeren, de installatiemap openen niet meer zo duidelijk.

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
"""Op 30 september 2026 kwam de eerste commit van PhotoCraft: Photoshop in pure Rust, volgens de makers clean room, door Brandon Thomas van ArtCraft. In oktober 2026 volgden klonen van zes andere Adobe-programma's, zoals Illustrator en Premiere, en zijn samenvatting ging viraal: software is over.

Ongeveer acht agents tegelijk. Op 5 december 2026: 83.000 sterren, meer dan 20.000 commits, meer dan 650 bijdragers, in twee maanden. Eerlijk: volgens eigen meting ongeveer 45% klaar voor dagelijks professioneel werk, gratis, open source, early alpha.

In het rood Eric Raymond, grondlegger van open source: the end of software secrecy is almost upon us. Kan een agent alles nabouwen door te kijken, dan blijft volgens hem enkel software op een server geheim.

Volgende slide: hoe organiseer je een clean room met agents, en is het echt clean room?""",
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
"""Twee soorten agents, en nooit één agent in beide rollen. Links de Observer: bedient Photoshop en beschrijft enkel het venster, nooit de installatiemap. Rechts de Implementer: bouwt met die beschrijving en publieke documentatie, zonder Photoshop en zonder onthouden modelkennis erover.

Linksonder het slimste stuk: een PSD, het bestandsformaat van Photoshop, bevat de lagen én het eindbeeld van Photoshop, dus elke PSD is een gratis test, het oracle. Op hun testbestanden klopt het voor 145 van de 258.

De barsten, onderaan midden: om voortgang te meten lazen ze installatiebestanden, zoals de sneltoetsenlijst, naar eigen zeggen enkel daarvoor. Net wat de Observer niet mag. Rechtsonder IQ Source, een bedrijf dat het project analyseerde: scheiding niet gedocumenteerd, maar ook geen bewijs van schending.

Hun eigen regel in rood: a statement that code is clean-room is not evidence. Clean room toon je aan, het is geen badge in een README. En waarom allemaal in Rust?""",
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
"""Iets luchtigers, met een les. Links een tweet: Go herschreven in Rust, 0% sneller, 100% meer Rust. Satire, maar er gingen wel meer dan 7 miljard tokens naartoe. Ruffle en PhotoCraft klonen gereverse-engineerde software in de taal die zelf het moeilijkst te reverse engineeren is.

Twee rewrites uit deel één, met hun keerzijde. In mei 2026 zette Claude de JavaScript-runtime Bun om van Zig naar Rust, ongeveer een miljoen regels, maar oude tests werden aangepast tot ze slaagden. Ubuntu 25.10 kreeg Rust-commando's, en een fout in date brak de automatische updates. Geheugenveilig is niet correct.

In rood: elke rewrite is black-box reverse engineering van je eigen oude versie, rare kantjes inbegrepen. Je tests zijn je scheidsrechter, en wie ze aanpast tot alles slaagt, gooit zijn oracle weg.

Blijft nog één vraag: wat mag er eigenlijk?""",
["Tweet: 'Go rewritten in Rust. 0% faster. 100% more Rust.' (satire)",
 "Ironie: klonen in Rust, en Rust is zelf het moeilijkst te reversen",
 "Bun Zig → Rust door Claude (05/2026): tests aangepast",
 "Ubuntu 25.10: Rust-date brak automatische updates; geheugenveilig ≠ correct",
 "Rewrite = black-box RE van je eigen voorganger; tests = oracle",
 "→ Wat mag?"],
    bron='x.com/Tmeister; heise.de (15/05/2026); omgubuntu.co.uk (10/2025)', case='Rust'))
