"""Slides deel D: Trend 3 (black-box reverse engineering met AI, clean room, PhotoCraft, de Rust-ironie),
het praktijkblok GTA VI en een rechtscase over klonen.

Zelfde mechanisme als inhoud_c.py: elke slide staat als (na_id, slide) en bouw.py voegt hem in na na_id.
Stand van zaken: 5 december 2026.
"""
from helpers import *

D = []


def na(sid, s):
    D.append((sid, s))


def lijstkaart(titel, items, kleur='blauw', size=31):
    """Kaart met titel en opsomming (card() laat geen lijst toe)."""
    fill, border, tc = {'rood': ('#F4CCCC', '#C00000', '#7F0000'), 'groen': ('#E2EFDA', '#70AD47', '#375623'),
                        'blauw': ('#DAE3F3', '#8FAADC', '#1F3864')}[kleur]
    li = ''.join(f'<li>{inline(i)}</li>' for i in items)
    return (f'<div style="background:{fill};border:1px solid {border};padding:22px 28px;display:flex;flex-direction:column;gap:10px;flex:1">'
            f'<p style="font-size:{size + 2}px;line-height:1.25;color:{tc};font-weight:700">{inline(titel)}</p>'
            f'<ul style="font-size:{size}px;line-height:1.4;color:{tc}">{li}</ul></div>')


# =====================================================================
# Trend 3: black-box reverse engineering met AI
# =====================================================================
na('goedkoop', divider('div-blackbox', 'Trend 3', 'Black-box reverse engineering met AI', 'Kan je een programma nabouwen zonder erin te kijken?',
"""Tot nu toe keken we bijna altijd in het programma: machinecode, bytecode, symbolen. De derde trend draait dat om. Wat als je nooit naar binnen kijkt, enkel naar wat het programma doet, en een AI-agent het dan nabouwt?

Dat is geen theorie meer. In oktober 2026 verscheen PhotoCraft: een Photoshop-kloon in Rust, grotendeels geschreven door AI-agents, met volgens de makers een clean room. We bekijken eerst de twee begrippen die je nodig hebt, black-box en clean room. Dan wat er verandert als de teams agents zijn. Dan PhotoCraft zelf, kritisch. En tot slot een ironie waar deze les mee begon: Rust.""",
["Tot nu toe: in het programma kijken (white-box)",
 "Trend 3: enkel gedrag bekijken en laten nabouwen door agents",
 "Case: PhotoCraft (okt. 2026), Photoshop in Rust",
 "→ White-box of black-box?"]))

na('div-blackbox', slide('kb-blackbox', 'White-box of black-box?',
    tabel(['', 'White-box', 'Black-box'],
          [['Waar kijk je naar?', 'De **code** zelf: machinecode, bytecode', 'Enkel het **gedrag**: invoer, uitvoer, bestanden, netwerk, documentatie'],
           ['Gereedschap', 'Disassembler, decompiler, debugger', 'Tests, logs, observatie, **differential testing**'],
           ['Wat leer je?', '**Hoe** het werkt', '**Wat** het doet'],
           ['Voorbeelden', 'Diablo, Mario 64, Snowboard Kids', 'Wine, Samba, Ruffle, PhotoCraft'],
           ['EU-recht', 'Art. 6: **strikt**, enkel voor interoperabiliteit', 'Art. 5(3): **mag**, ook als de licentie het verbiedt']], [20, 38, 42], 29)
    + h3('Het origineel als oracle: het beslist wat "juist" is', 34)
    + flow(card('1. Invoer maken', 'Eigen bestand, klik, netwerkpakket', size=28),
           card('2. Beide uitvoeren', 'Origineel **en** nabouw', size=28),
           card('3. Uitvoer vergelijken', 'Pixels, tekst, bytes', size=28),
           rood('4. Verschil?', 'Een bug in de nabouw, of een nieuw stukje specificatie', size=28)),
"""Twee manieren om een programma te onderzoeken. Tot nu toe deden we bijna altijd white-box: je kijkt in de code zelf, met een disassembler, een decompiler of een debugger. Dan leer je hoe het programma werkt. Diablo, Mario 64 en Snowboard Kids waren white-box.

Black-box is het omgekeerde. Je kijkt nooit naar binnen. Je geeft het programma invoer en kijkt wat eruit komt: de uitvoer, de bestanden die het schrijft, het netwerkverkeer, de documentatie. Dan leer je wat het doet, niet hoe. Wine bootst Windows na op die manier. Samba, de software waarmee Linux met Windows-netwerkschijven praat, ontstond doordat Andrew Tridgell in de jaren negentig het netwerkverkeer van Windows bekeek, pakket per pakket. Ruffle vergelijkt elke test met de uitvoer van de echte Flash Player. En PhotoCraft, dat we zo bekijken.

Juridisch is het verschil groot. White-box valt in Europa onder artikel 6: decompileren mag enkel voor interoperabiliteit en onder strikte voorwaarden. Black-box valt onder artikel 5, lid 3: wie het programma rechtmatig gebruikt, mag het observeren, bestuderen en testen, en geen licentie kan dat verbieden. Daarom kiezen nabouwprojecten bijna altijd black-box.

Onderaan het belangrijkste idee: het origineel is je oracle. Een oracle is iets dat voor elke invoer zegt wat het juiste antwoord is. Je maakt een invoer, je voert hem uit in het origineel en in je nabouw, en je vergelijkt de uitvoer. Is er een verschil, dan heb je een bug gevonden, of een stukje gedrag dat nog nergens beschreven stond. Dat heet differential testing. Herinner je de matching decompilation van Mario 64: daar was de compiler het oracle. Hier is het het programma zelf.

En hier komt AI binnen. Die lus is saai, eindeloos en goed te controleren. Dat is precies het soort werk waar agents goed in zijn: honderden keren proberen, vergelijken en bijsturen.""",
["White-box: in de code kijken → hoe het werkt (Diablo, Mario 64)",
 "Black-box: enkel gedrag → wat het doet (Wine, Samba, Ruffle, PhotoCraft)",
 "EU: white-box = art. 6 strikt; black-box = art. 5(3), contract kan het niet verbieden",
 "Oracle: het origineel beslist; differential testing = invoer → beide → vergelijken",
 "Saaie, controleerbare lus → ideaal voor agents",
 "Examen: white-box vs black-box, oracle, differential testing",
 "→ Clean room"], kern=True, bron='Richtlijn 2009/24/EG art. 5(3), 6; A. Tridgell, "How Samba was written" (2003)'))

na('kb-blackbox', slide('kb-cleanroom', 'Clean room design: twee teams en een muur',
    flow(rood('Team A ("vuil")', 'Bestudeert het origineel. Schrijft een **specificatie** van het gedrag, **zonder code**.', size=30),
         card('Controle', 'Een jurist kijkt of er geen code, namen of tekst in de specificatie sluipen.', size=30, fill='#FFF2CC', border='#BF9000', tc='#7F6000'),
         groen('Team B ("schoon")', 'Heeft het origineel **nooit gezien**. Bouwt enkel met de specificatie.', size=30))
    + row(col(h3('Waarom die moeite?', 34),
              ul(['Auteursrecht beschermt de **uitdrukking** (code), niet het **idee** (gedrag)',
                  'Team B kan **bewijzen** dat zijn code onafhankelijk ontstond',
                  'Klassieker: **Phoenix** bouwt in 1984 een BIOS die werkt als die van IBM, en maakt zo de pc-klonen mogelijk'], size=31), flex='1.15'),
          col(h3('Wat het niet oplost', 34),
              ul(['**Octrooien**: onafhankelijk uitgevonden helpt niet',
                  '**Merken** en namen',
                  'Info die Team A **onrechtmatig** verkreeg (gelekte code)',
                  'In de VS: een **contract** dat het verbiedt'], size=31)), gap=48),
"""Black-box zegt hoe je kijkt. Clean room design zegt hoe je een team organiseert zodat je achteraf kan bewijzen dat je niets gekopieerd hebt.

Twee teams met een muur ertussen. Team A, het vuile team, bestudeert het origineel. Het mag het gebruiken, testen en soms zelfs decompileren, maar het schrijft enkel een specificatie: wat doet het programma, welke invoer geeft welke uitvoer. Geen code, geen variabelenamen, geen stukken tekst. In het midden controleert iemand, vaak een jurist, dat er niets doorsijpelt. Team B, het schone team, heeft het origineel nooit gezien en bouwt enkel met die specificatie.

Waarom die moeite? Auteursrecht beschermt de uitdrukking, de code, niet het idee, het gedrag. Als iemand je beschuldigt van kopiëren, kan team B aantonen dat het de code nooit gezien heeft. De bekendste toepassing: in 1984 bouwde Phoenix Technologies op die manier een BIOS die zich gedroeg als die van IBM, zonder de code van IBM te gebruiken. Fabrikanten konden die BIOS kopen, en zo ontstond de markt van IBM-compatibele pc's. Ook Compaq deed het zo.

Wat het niet oplost: octrooien. Een octrooi beschermt een uitvinding, ook als je ze zelf opnieuw uitvond. Merken: je mag je product niet Photoshop noemen. Informatie die team A onrechtmatig verkreeg, zoals gelekte broncode: dan is de hele keten besmet. En in de Verenigde Staten kan een licentie reverse engineering verbieden, zoals we bij bnetd zullen zien. In Europa kan dat voor observeren en testen niet.

Onthoud: clean room is een proces dat je moet kunnen aantonen. Het is geen eigenschap van de code.""",
["Team A bestudeert en schrijft specificatie zonder code → controle → Team B bouwt, zag origineel nooit",
 "Doel: bewijs van onafhankelijke creatie; auteursrecht beschermt code, niet idee",
 "Phoenix 1984: IBM-compatibele BIOS → pc-klonen",
 "Lost niet op: octrooien, merken, gelekte bronnen, (VS) contract",
 "Clean room = aantoonbaar proces, geen eigenschap van de code",
 "Examen: de twee teams, waarom, en wat het niet oplost",
 "→ Wat als de teams agents zijn?"], kern=True, bron='Richtlijn 2009/24/EG art. 1(2); en.wikipedia.org/wiki/Clean-room_design (Phoenix, 1984)'))

na('kb-cleanroom', slide('kb-cleanroom-ai', 'Clean room met agents: wat verandert er?',
    tabel(['Klassiek', 'Met agents'],
          [['Twee teams van mensen', 'Twee soorten **agentsessies**: een die observeert, een die bouwt'],
           ['De muur: aparte kantoren', 'De muur: **regels**, aparte sessies en **logs**'],
           ['Jaren werk', '**Weken**: duizenden pull requests'],
           ['Bewijs: getuigen en documenten', 'Bewijs: logs, specificaties, de geschiedenis in git']], [40, 60], 31)
    + h3('Drie nieuwe vragen', 36)
    + row(rood('1. Het geheugen van het model', 'Zat de originele code, of gelekte code, in de **trainingsdata**? Team B was dan nooit echt "schoon".', size=29),
          rood('2. Wie controleert de muur?', 'Een sessie kan een regel negeren of zich vergissen. Een **verklaring** is geen bewijs.', size=29),
          rood('3. Wat is nog "observeren"?', 'Strings in de binary lezen? Een instellingenbestand openen? Uitvoer **meten** en een model fitten?', size=29), gap=28, align='stretch'),
"""Wat verandert er als de twee teams AI-agents zijn? Op het eerste gezicht weinig. De observerende sessie bedient het programma en schrijft een specificatie. De bouwende sessie krijgt enkel die specificatie. De muur zijn geen aparte kantoren meer, maar regels: aparte sessies, beperkte rechten en logs van wat elke agent gezien heeft. En wat vroeger jaren duurde, duurt nu weken.

Maar er komen drie nieuwe vragen bij, en die zijn examenstof.

Eén: het geheugen van het model. Een menselijk schoon team heeft het origineel echt nooit gezien. Een taalmodel is getraind op een groot deel van het internet. Zat daar broncode van het origineel in, of gelekte code, of een open-source kloon onder GPL? Dan is de bouwende agent misschien nooit schoon geweest, ook al kreeg hij enkel de specificatie. We zagen dat al bij chardet.

Twee: wie controleert de muur? Bij mensen zijn er getuigen en documenten. Een agent kan een regel negeren, iets uit zijn context halen of zich vergissen. Dat een project zegt dat het clean room werkt, bewijst niets. Je hebt logs nodig die iemand anders kan nakijken.

Drie: wat telt nog als observeren? Een venster bekijken, zeker. Maar een instellingenbestand in de installatiemap openen? Strings uit de binary lezen? Duizend uitvoerbestanden meten en daar parameters op fitten? De grens tussen black-box en white-box wordt vaag, en de wet gaf daar nog geen antwoord op.

Kijk nu hoe PhotoCraft met die drie vragen omgaat.""",
["Teams → agentsessies; muur → regels, aparte sessies, logs; jaren → weken",
 "Vraag 1: trainingsdata, was het model ooit schoon?",
 "Vraag 2: wie controleert de muur? Verklaring ≠ bewijs",
 "Vraag 3: waar stopt observeren? strings, bestanden, metingen",
 "Examen: de drie vragen",
 "→ Case: PhotoCraft"], kern=True))

na('kb-cleanroom-ai', slide('case-photocraft', 'PhotoCraft: Photoshop nagebouwd door agents',
    tijdlijn([('30/09/2026', 'Eerste commit van **PhotoCraft**: Photoshop, "rebuilt in pure Rust"'),
              ('05/10/2026', 'Eric S. Raymond: "**The end of software secrecy** is almost upon us"'),
              ('okt 2026', 'Zeven apps: ook Illustrator, Premiere, Lightroom, Acrobat, After Effects, InDesign'),
              ('05/12/2026', '**83.000** sterren, **20.500** commits, **650+** bijdragers')], size=26)
    + row(groot_getal('~8', 'agents met **Claude Opus 5.5** tegelijk (volgens het project)', size=96),
          groot_getal('500+', '**commando\'s**: UI, CLI en MCP-server gebruiken dezelfde', size=96),
          groot_getal('~45%', 'klaar voor **echt werk**, volgens hun eigen meting (functies: ~76%)', size=96), gap=40)
    + p('Brandon Thomas (ArtCraft): "**Software is over.**" Gratis, open source (MIT/Apache-2.0), early alpha.', 32),
"""De case. Op 30 september 2026 verscheen de eerste commit van PhotoCraft, met als ondertitel: een clean-room-herimplementatie van Adobe Photoshop, herbouwd in pure Rust. De drijvende kracht is Brandon Thomas van ArtCraft. Volgens berichten was de aanleiding ergernis over de abonnementskosten en de opzegboete van Adobe. Binnen enkele weken volgden klonen van zes andere Adobe-programma's: Illustrator, Premiere, Lightroom, Acrobat, After Effects en InDesign. De samenvatting van Thomas werd viraal: software is over.

Hoe? Volgens het project zelf met Claude Opus 5.5-agents, ongeveer acht tegelijk. Hun planningsdocumenten rekenden 140 tot 220 agent-uren voor 95 procent van de functies. Dat is een eigen schatting, geen gemeten verbruik.

De cijfers van vandaag, 5 december: 83.000 sterren op GitHub, meer dan 20.000 commits en meer dan 650 bijdragers, in twee maanden. Elke menuoptie is een commando, meer dan 500, en de gebruikersinterface, de command line en een MCP-server roepen dezelfde commando's aan. Een agent kan het programma dus volledig bedienen. Zo maakten ze zelfs de screenshots in hun README.

Hoe goed is het? Eerlijk gezegd door de makers zelf: ongeveer 76 procent van de functies van Photoshop bestaat in een of andere vorm, maar klaar voor dagelijks professioneel werk is het voor ongeveer 45 procent, in een marge van 40 tot 50. Ze noemen het zelf early alpha.

Op 5 oktober tweette Eric Raymond, een van de grondleggers van de open-sourcebeweging, dat het einde van softwaregeheimhouding nabij is. Enkel software die achter een netwerkverbinding draait, blijft volgens Raymond geheim. Dat is de vraag voor de volgende slides: hoe bouw je dit na, en is het echt clean room?""",
["30/09/2026 eerste commit; okt.: zeven Adobe-klonen (ArtCraft, Brandon Thomas)",
 "~8 Opus 5.5-agents tegelijk (projectclaim); plan: 140–220 agent-uren voor 95%",
 "05/12: 83k sterren, 20.500 commits, 650+ bijdragers; 500+ commando's, ook via MCP",
 "Eigen meting: functies ~76%, klaar voor echt werk ~45%; early alpha",
 "ESR 05/10: 'the end of software secrecy'; enkel SaaS blijft geheim",
 "→ Hoe organiseren ze de clean room?"],
    bron='github.com/storytold/photocraft (README, docs/target-app-parity.md); flowtivity.ai (08/10/2026); x.com/esrtweet (05/10/2026)', case='Adobe'))

na('case-photocraft', slide('case-photocraft-muur', 'De muur van PhotoCraft: Observer en Implementer',
    row(lijstkaart('Observer-agent: bedient Photoshop',
                   ['Schrijft **enkel** een gedragsspecificatie',
                    'Enkel eigen invoer; screenshots van het **venster**',
                    '**Geen** debugger, geheugen of netwerkverkeer',
                    '**Niets** lezen of decompileren uit de installatie',
                    'Notities blijven in een niet-gepubliceerde map'], 'rood'),
        pijl(),
        lijstkaart('Implementer-agent: schrijft de code',
                   ['Mag Photoshop **niet** bedienen of de installatie lezen',
                    'Werkt met specificaties, publieke documentatie, formaatspecificaties',
                    'Vermeldt zijn **bronnen** in de code',
                    'Leest **geen GPL-code**'], 'groen'), gap=24, align='stretch')
    + row(card('Tegen het geheugen van het model', '"You MUST NOT use **remembered knowledge** of a proprietary product\'s internals."', size=29),
          card('Tegen mooie woorden', '"A statement that code is clean-room is **not evidence**."', size=29),
          card('Gratis oracle', 'Elke PSD bevat Photoshops **eigen samengestelde beeld**. Klopt hun render? 145 van 258 eigen testbestanden.', size=29), gap=28, align='stretch')
    + p('Eén agentsessie mag **nooit beide rollen** hebben.', 34, ROOD),
"""Hoe organiseert PhotoCraft de clean room? Het project heeft een standaard die elke agent moet volgen, en die is verrassend concreet.

Er zijn twee rollen, en één agentsessie mag nooit beide hebben. De Observer bedient Photoshop. Hij mag enkel een gedragsspecificatie schrijven: wat ziet de gebruiker, wat doet hij, wat is het resultaat. Hij werkt enkel met invoer die het project zelf maakt, en neemt enkel screenshots van het venster, niet van het hele bureaublad. Hij mag Photoshop niet instrumenteren: geen debugger, geen geheugen uitlezen, geen netwerkverkeer bekijken. En hij mag niets lezen of decompileren uit de installatiemap. Zijn notities blijven in een map die nooit gepubliceerd wordt.

De Implementer schrijft de code. Hij mag Photoshop niet bedienen en de installatie niet lezen. Hij werkt met de specificaties van de Observer, met publieke documentatie en met de officiële specificatie van het PSD-formaat. Hij vermeldt zijn bronnen in de code. En hij mag geen GPL-code lezen, zodat er ook geen open-sourcecode met een andere licentie in sluipt, zoals die van GIMP.

Onderaan drie regels die precies de vragen van daarnet beantwoorden. Links, vraag één, het geheugen van het model: je mag geen onthouden kennis gebruiken over de binnenkant van een commercieel product, zoals interne klassenamen. Alles moet uit een publieke bron of een observatie komen. In het midden, vraag twee: dat iemand zegt dat code clean room is, is geen bewijs. Een reviewer die code ziet die verdacht lijkt op een andere implementatie, moet vragen stellen.

En rechts het slimste stuk, het oracle. Een PSD-bestand bevat naast de lagen ook het samengestelde beeld zoals Photoshop het zelf berekende. Elke PSD die iemand ooit met Photoshop opsloeg, is dus een gratis test: laat PhotoCraft de lagen samenstellen en vergelijk met het beeld van Photoshop. Op hun eigen verzameling Photoshop-bestanden klopt dat voor 145 van de 258. Dat is black-box in zijn zuiverste vorm: het bestandsformaat draagt zijn eigen antwoordsleutel mee.""",
["Observer: bedient Photoshop, enkel gedragsspec; geen debugger/traffic; niets uit de installatie",
 "Implementer: bedient Photoshop niet; werkt met specs, publieke docs, PSD-specificatie; geen GPL",
 "Eén sessie nooit beide rollen",
 "Regel tegen modelgeheugen: geen 'remembered knowledge' van internals",
 "'A statement that code is clean-room is not evidence'",
 "Oracle: PSD bevat Photoshops eigen composite → 145/258 kloppen",
 "→ Maar is het echt clean room?"],
    bron='github.com/storytold/craft-contrib (standards/clean-room.md); photocraft AGENTS.md regel 23; docs/roadmap.md (22/10/2026)', case='Adobe'))

na('case-photocraft-muur', slide('case-photocraft-kritisch', 'Is het echt clean room? Een kritische blik',
    row(col(h3('Wat anderen zeggen', 34),
            ul(['**Raymond** oppert dat Photoshop eerst gedecompileerd werd. **Zonder** bewijs',
                '**IQ Source**: "I did not find that separation documented. I did not find evidence it was broken, either."',
                '**OMG! Ubuntu**: dezelfde knop op dezelfde plaats is nog geen **zelfde resultaat**',
                'Testers: **Japanse invoer** werkte niet, haperingen bij grote PSD\'s'], size=29), flex='1.1'),
        col(h3('Wat hun eigen documenten tonen', 34),
            ul(['Om hun voortgang te **meten**, lazen ze in de installatie van Photoshop 2026: het sneltoetsenbestand, plug-in-vlaggen, **strings in de binary**. De Observer mag dat net niet',
                'Regel: geen **merknamen** van andere bedrijven. De README noemt toch "Content-Aware Move" en "Select Subject"',
                'Uitvoer meten en daarop fitten: "need their own decision". Een **open vraag**, ook voor hen'], size=29)), gap=48)
    + p('Clean room is een proces dat je moet kunnen **aantonen**, geen badge in een README.', 36, ROOD),
"""Is het dan echt clean room? Kijk kritisch, en kijk naar wie wat zegt.

Links de buitenwereld. Eric Raymond opperde volgens verslagen dat Photoshop eerst gedecompileerd werd en dat een model van die specificatie Rust maakte. Bewijs daarvoor is er niet. Het is een gok, geen feit. Een adviesbureau, IQ Source, zocht het na en schreef het eerlijkst: ik vond die scheiding niet gedocumenteerd, maar ik vond ook geen bewijs dat ze geschonden werd. OMG! Ubuntu wees op iets anders: dezelfde functie op dezelfde plaats met dezelfde naam is nog niet hetzelfde gedrag of dezelfde uitvoer. En testers vonden gewone problemen: Japanse invoer werkte niet, grote PSD's haperden.

Rechts wordt het interessanter: wat de eigen documenten van het project tonen. Om te meten hoe ver ze staan, inspecteerden ze de installatie van Photoshop 2026: het bestand met standaardsneltoetsen, de vlaggen van de bestandsformaat-plug-ins, en strings in het hoofdprogramma, zoals de namen van gereedschappen. Ze zeggen erbij: zonder het programma te starten, en het diende om te meten, niet om code te schrijven. Maar hun eigen regel voor de Observer zegt: niets lezen uit de installatie. Dat is precies vraag drie van daarnet: waar stopt observeren?

Een tweede spanning. Hun regels verbieden handelsnamen van andere bedrijven voor functies. Toch noemt de README gereedschappen als Content-Aware Move en Select Subject, namen die Adobe bedacht.

En de derde: hun standaard zegt letterlijk dat metingen van de uitvoer van het programma, waarop je parameters van je eigen model fit, nog niet geregeld zijn en een eigen beslissing nodig hebben. Ook de makers zelf weten dus niet precies waar de grens ligt.

Het besluit is niet dat PhotoCraft fout zit. Het besluit is: clean room is een proces dat je moet kunnen aantonen, met logs en documenten. Het is geen badge in een README. En dat geldt ook voor jouw project, als je ooit iets nabouwt.""",
["ESR: vermoedt decompilatie, zonder bewijs",
 "IQ Source: scheiding niet gedocumenteerd, maar ook geen bewijs van schending",
 "OMG! Ubuntu: zelfde knop ≠ zelfde resultaat; testers: Japanse invoer, haperingen",
 "Eigen docs: installatie gelezen om te meten (sneltoetsen, strings) ↔ Observer-regel",
 "Naamregel ↔ 'Content-Aware Move', 'Select Subject' in README",
 "Uitvoer meten en fitten: open vraag, ook voor hen",
 "Clean room = aantoonbaar proces, geen badge",
 "→ En waarom alles in Rust?"],
    bron='iqsource.ai (15/10/2026); explainx.ai; omgubuntu.co.uk (10/2026); hoangyell.com (07/10/2026); photocraft README, docs/', case='Adobe'))

na('case-photocraft-kritisch', slide('case-rust-ironie', 'De ironie van "alles herschrijven in Rust"',
    row(col(img('tweet-rust.jpg', hoog=640, rand=True),
            p('Satire, maar met echte cijfers: 7,34 miljard tokens, $ 2.000+.', 24, '#7F7F7F'), flex='none', gap=10),
        col(card('Bun: van Zig naar Rust, door Claude', 'Mei 2026: **2.188 bestanden**, ± 1 miljoen regels. Kritiek: oude **tests aangepast** zodat ze slagen, veel `unsafe`.', size=29),
            card('Rust-coreutils in Ubuntu 25.10', 'De nieuwe `date` gaf altijd de **huidige datum** terug. Gevolg: automatische updates werkten niet meer.', size=29),
            card('TypeScript 7: naar Go, niet naar Rust', 'Microsoft (2025) koos Go omdat de **structuur van de code** dan behouden blijft: een port, geen herontwerp.', size=29),
            rood('De les', 'Elke rewrite is black-box reverse engineering van je **eigen voorganger**. De taal is het makkelijke deel, het **gedrag** het moeilijke. Pas je de tests aan, dan gooi je je **oracle** weg.', size=30)), gap=40),
"""Een beetje humor, met een les. Links een tweet die rondging: Go herschreven in Rust. Nul procent sneller, honderd procent meer Rust. Compileertijd 53 keer langer, 17,8 keer meer hype, en als reden om te herschrijven: iedereen deed het. Onderaan: benchmarks verzonnen, migratie verplicht. Het is satire, maar volgens de tweet gingen er echt meer dan zeven miljard tokens en drie weken in één run naartoe.

Waarom is dat grappig? Kijk naar deze les. Ruffle: Rust. dirplayer, de Shockwave-speler: Rust. PhotoCraft: honderd procent Rust, met een badge in de README. Eric Raymond decompileerde een oud DOS-spel en zette het om naar Rust. En de grootste ironie: we zagen in deel vier dat gestripte Rust een van de moeilijkste talen is om te reverse engineeren. De klonen van software die gereverse-engineerd werd, zijn geschreven in de taal die zelf het moeilijkst te reverse engineeren is.

Rechts drie echte verhalen. Bun, de JavaScript-runtime onder Claude Code, werd in mei 2026 door Claude van Zig naar Rust omgezet: meer dan tweeduizend bestanden, ongeveer een miljoen regels. De kritiek: sommige oude tests werden aangepast zodat de Rust-versie ze haalde, en de code gebruikt veel unsafe, wat het voordeel van Rust deels tenietdoet.

Ubuntu verving in versie 25.10 de klassieke Unix-commando's door Rust-versies. De nieuwe date gaf in een bepaald geval altijd de huidige datum terug in plaats van de datum van een bestand. Gevolg: het systeem dat automatisch updates zoekt, werkte niet meer. Geheugenveilig is niet hetzelfde als correct.

En Microsoft herschreef de TypeScript-compiler, maar in Go, niet in Rust. Hun argument: Go lijkt qua structuur genoeg op de bestaande code om bestand per bestand te porten, terwijl Rust een herontwerp had gevraagd.

De les, en die past bij deze trend: elke rewrite is black-box reverse engineering van je eigen voorganger. Je moet al het gedrag nabouwen, ook de rare kantjes waar iemand op rekent. De taal kiezen is het makkelijke deel. En de tests zijn je oracle: als je ze aanpast tot de nieuwe versie slaagt, heb je geen bewijs meer dat ze hetzelfde doet.""",
["Tweet: 'Go rewritten in Rust. 0% faster. 100% more Rust.' Satire, 7,34 mld tokens",
 "Ironie in deze les: Ruffle, dirplayer, PhotoCraft, ESR → Rust; en Rust is zelf het moeilijkst te reversen",
 "Bun Zig → Rust door Claude (05/2026): tests aangepast, veel unsafe",
 "Ubuntu 25.10: Rust-date brak automatische updates; geheugenveilig ≠ correct",
 "TypeScript 7 → Go, niet Rust: structuur behouden",
 "Rewrite = black-box RE van je voorganger; tests = oracle",
 "→ Wat mag in Europa?"],
    bron='x.com/Tmeister; heise.de (15/05/2026); omgubuntu.co.uk (10/2025); devblogs.microsoft.com/typescript (11/03/2025)', case='Rust'))


# =====================================================================
# Recht: mag je Photoshop nabouwen?
# =====================================================================
na('case-rechtszaken', slide('case-recht-klonen', 'Mag je Photoshop nabouwen?',
    tabel(['Zaak', 'Wat gebeurde er?', 'Wat leren we?'],
          [['**SAS v. WPL** (HvJ, 2012)', 'WPL bouwde de SAS-software na door de **leereditie te observeren en testen**', 'Functionaliteit, programmeertaal en **bestandsformaten** zijn niet beschermd; art. 5(3) mag'],
           ['**Lotus v. Borland** (VS, 1995)', 'Borland nam de **menustructuur** van Lotus 1-2-3 over', 'Een menustructuur is een **bedieningsmethode**, geen beschermde expressie'],
           ['**Google v. Oracle** (VS, 2021)', 'Google kopieerde ± 11.500 regels **API-declaraties** van Java', '**Fair use**; de implementatie schreef Google zelf']], [22, 40, 38], 29)
    + row(groen('Mag dus (EU)', 'Gedrag observeren, functies, menu-indeling, PSD lezen en schrijven', size=30),
          rood('Mag niet', 'Code, iconen en artwork kopiëren; merknamen; octrooien schenden', size=30),
          rood('En GTA VI?', 'Art. 5(3) en 6 gelden enkel voor wie het programma **rechtmatig** gebruikt. Een gelekte build valt erbuiten.', size=30), gap=28, align='stretch'),
"""Dan de juridische vraag bij PhotoCraft: mag je Photoshop nabouwen? Drie uitspraken geven het kader.

De belangrijkste voor ons is Europees: SAS Institute tegen World Programming, Hof van Justitie, 2012. World Programming bouwde de statistische software van SAS na, zodat klanten hun bestaande scripts konden blijven gebruiken. Ze kochten daarvoor de leereditie van SAS en observeerden en testten die, precies zoals artikel 5, lid 3 toelaat. Het Hof oordeelde: de functionaliteit van een programma, de programmeertaal en de bestandsformaten zijn niet beschermd door het auteursrecht. En een licentie kan dat observeren niet verbieden. Dat is exact het model van PhotoCraft, en van Ruffle.

Twee Amerikaanse zaken. Lotus tegen Borland, 1995: Borland nam de volledige menustructuur van het rekenblad Lotus 1-2-3 over, zodat gebruikers niet moesten herleren. Het hof oordeelde dat een menustructuur een bedieningsmethode is, geen beschermde expressie. Denk aan PhotoCraft: menu's en sneltoetsen staan waar je handen ze verwachten. En Google tegen Oracle, 2021: Google kopieerde de declaraties van ongeveer 11.500 regels Java-API voor Android, en schreef de implementatie zelf. Het Hooggerechtshof noemde dat fair use.

Wat mag dus? Gedrag observeren, functies nabouwen, de menu-indeling volgen, PSD-bestanden lezen en schrijven. Wat mag niet? De code zelf, iconen en artwork kopiëren, merknamen gebruiken, en octrooien blijven gelden.

En dan rechts de brug naar GTA VI, dat we al zagen. Artikel 5, lid 3 en artikel 6 beschermen de rechtmatige gebruiker: wie het programma gekocht heeft of het mag gebruiken. Een gelekte build van een spel dat nog niet uit is voor pc, valt daar helemaal buiten. Daarom kon Take-Two zo hard optreden, en daarom moeten N64Recomp en XenonRecomp je eigen exemplaar gebruiken.""",
["SAS v. WPL (HvJ C-406/10, 2012): functionaliteit, taal, bestandsformaten niet beschermd; observeren via leereditie mag",
 "Lotus v. Borland (1995): menustructuur = bedieningsmethode",
 "Google v. Oracle (2021): API-declaraties kopiëren = fair use, implementatie zelf geschreven",
 "Mag: gedrag, functies, menu-indeling, PSD. Niet: code, iconen, merknamen, octrooien",
 "GTA VI: gelekte build → geen rechtmatige gebruiker → geen art. 5(3)/6",
 "→ Ethiek"],
    bron='HvJ C-406/10 (02/05/2012); 49 F.3d 807 (1st Cir. 1995); 593 U.S. 1 (2021)', case='Recht'))


# =====================================================================
# Praktijk: GTA VI, een console-exclusive op pc? (na deel 6, consoles)
# =====================================================================
na('case-consoles', divider('div-gta', 'Praktijk', 'GTA VI: een console-exclusive op pc?', 'Wat gebeurt er als een console eigenlijk een pc is?',
"""Een praktijkblok, en het meest gedetailleerde van de les. Op 19 november 2026 verscheen Grand Theft Auto VI, enkel voor PlayStation 5 en Xbox Series. Volgens Take-Two bracht de game op de eerste dag 3,79 miljard dollar op, de grootste lancering in de geschiedenis van entertainment. Een pc-versie is niet aangekondigd.

Binnen twee weken lekte een volledige Xbox-versie, verschenen er tientallen projecten om ze op pc te laten draaien, sommige met hordes AI-agents, en haalde Take-Two met 22 DMCA-verzoeken bijna 14.000 repositories van GitHub.

We volgen het verhaal stap voor stap, omdat het bijna elk begrip uit de les raakt: wat een binary prijsgeeft, waarom de processor hier niet het probleem is, hoe je een programma laat draaien op een systeem waarvoor het niet gemaakt is, waarom de grafische kaart het echte werk is, hoe je beweringen controleert, en wat de wet zegt. Een waarschuwing vooraf: veel beweringen in dit verhaal zijn door niemand onafhankelijk gecontroleerd. Bij elke claim zeg ik wie ze doet.""",
["GTA VI: 19/11/2026, enkel PS5 en Xbox Series; $3,79 mld op dag één (volgens Take-Two); geen pc-versie",
 "Twee weken: lek, tientallen port-projecten, 22 DMCA-notices, ± 13.900 repos weg",
 "Raakt bijna elk begrip: binary, ISA, loader, GPU, verificatie, recht",
 "Veel claims ongecontroleerd: telkens zeggen wie iets beweert",
 "→ De tijdlijn"]))

na('div-gta', slide('case-gta6-tijdlijn', 'Twee weken in november',
    tabel(['Datum', 'Wat gebeurde er?', 'Begrip uit de les'],
          [['19/11', 'Release. "**Cyberleek**" zet een Xbox-build van **209 GB** (versie 1.0.2.1) op torrents, **zonder** het hoofdprogramma', 'Wat je levert, ligt op straat'],
           ['21/11', '**Leonida** op GitHub, van een scholier (15 jaar volgens eigen zeggen). Discord: bijna **180.000** leden', 'Snelheid van de community'],
           ['23/11', 'Het programma lekt: `game_scarlett_master.exe`, met een manifest en een memecoin', 'De binary is het doelwit'],
           ['24/11', '1e DMCA: Leonida + **3.007** repos. Discord verdwijnt. "I quit guys. I\'m sorry."', 'Recht: auteursrecht'],
           ['01/12', '2e golf: **11** notices, ± **7.860** repos (VIctory: 2.700, VIctory-NVIDIA: 3.400)', 'Forks tellen mee'],
           ['03/12', '3e golf: **10** notices, ± **3.030** repos, ook **XCL** en **Mandy**, de opvolger van Leonida', 'Ook "lege" tools']], [10, 64, 26], 30)
    + p('Samen: **22 notices, ± 13.900 repositories**, waarvan de meeste forks. Geen enkele tegenvordering (5/12).', 32, ROOD),
"""Eerst de feiten op een rij, met de datum en het begrip uit de les dat erbij hoort.

19 november, de dag van de release. Een lekker die zich Cyberleek noemt, en al sinds augustus beelden van de game lekte, zet een Xbox-versie van 209 gigabyte online. Versie 1.0.2.1, november 2026. Maar het belangrijkste bestand ontbreekt: het hoofdprogramma. Cyberleek koppelde de vrijgave daarvan aan de koers van een eigen memecoin. Volgens Take-Two zelf werden de gestolen bestanden op 20 november verspreid. Dat verschil van een dag zie je in verschillende bronnen terug.

21 november: Leonida verschijnt op GitHub, gestart door een scholier die zegt vijftien te zijn. De Discord-server groeit naar ongeveer 180.000 leden. 23 november lekt het hoofdprogramma alsnog, game_scarlett_master.exe. Scarlett is de codenaam van de Xbox Series. Het manifest erbij zegt dat het gaat om strijd tegen het anti-consumentisme in de game-industrie. Het verhaal en het einde van de game bleven bewust buiten het lek.

24 november komt het eerste DMCA-verzoek van Take-Two: Leonida en 3.007 repositories, bijna allemaal forks. Het oorspronkelijke project zelf was volgens Decrypt toen al door de maker verwijderd. Dezelfde dag verdwijnt de Discord-server. De projectleider schrijft: I quit guys, I'm sorry, en noemt school, sport en boze volwassenen. Een dag later klinkt het: Leonida is not dead.

Dan de grote golven. Op 1 december elf verzoeken voor bijna 7.900 repositories, vooral rond een project dat VIctory heet en de fork VIctory-NVIDIA. Op 3 december nog tien, voor ongeveer 3.000 repositories, waaronder XCL, een compatibiliteitslaag voor Xbox-programma's, en Mandy, de opvolger van Leonida.

Samen 22 verzoeken en bijna 13.900 repositories. Let op: dat zijn geen 13.900 projecten. GitHub schakelt bij een verzoek het hele netwerk van forks uit als het oorspronkelijke project nog actief geforkt wordt. En tot vandaag heeft niemand een tegenvordering ingediend.""",
["19/11 release; Cyberleek: 209 GB Xbox-build 1.0.2.1, zonder exe (Take-Two zegt: 20/11)",
 "21/11 Leonida; scholier (15, volgens eigen zeggen); Discord ± 180.000",
 "23/11 exe gelekt (game_scarlett_master.exe; Scarlett = Xbox Series), manifest, memecoin",
 "24/11 DMCA 1: 3.007 repos; Discord weg; 'I quit' en daarna 'NOT dead'",
 "01/12: 11 notices ± 7.860 repos; 03/12: 10 notices ± 3.030 (XCL, Mandy)",
 "Totaal 22 notices ± 13.900 repos, vooral forks; geen tegenvordering",
 "→ Waarom kon dit zo snel?"],
    bron='github.com/github/dmca (2026/11/2026-11-24-take-two.md, 2026/12); Notebookcheck (22–23/11/2026); heise; Decrypt (24/11)', case='Games'))

na('case-gta6-tijdlijn', slide('case-gta6-isa', 'Dezelfde processor, en toch geen pc',
    tabel(['Console', 'Processor', 'Wat moet je vertalen?'],
          [['PlayStation 3 (2006)', 'Cell: PowerPC + 7 SPE\'s, **big-endian**', 'Elke instructie: emuleren of vooraf vertalen'],
           ['Xbox 360 (2005)', 'Xenon: PowerPC, **big-endian**', 'Elke instructie (XenonRecomp: PowerPC → C++)'],
           ['Xbox Series (2020)', 'AMD Zen 2: **x86-64**, net als je pc', '**Niets** aan de CPU-code: het `.exe` draait zo']], [24, 38, 38], 29)
    + row(col(h3('Het werk verschuift naar vier plaatsen', 33),
              ul(['**Systeem-API\'s** van de Xbox nabootsen (HLE), zoals Wine',
                  '**GPU-code** vertalen: 26.503 voorgecompileerde shaders',
                  '**Geheugen**: console deelt het, je pc niet',
                  '**Kleine verschillen**: AMD-instructies `insertq`/`extrq` (SSE4a) die Intel niet heeft'], size=29), flex='1.2'),
          rood('"Recompilation"?', 'Leonida noemde zich een "Native PC **Recompilation**". Maar de CPU-code draait gewoon: het is eerder **Wine voor de Xbox**. Een echte static recompiler van dezelfde maker vertaalt ARM64 naar C.', size=29), gap=40),
"""Waarom kon dit in dagen, terwijl de pc-versie van een PlayStation 3-game jaren werk is? Het antwoord zit in de processor.

De PlayStation 3 had de Cell-processor: een PowerPC-kern met zeven extra rekeneenheden, en big-endian. De Xbox 360 had ook een PowerPC. Elke instructie van zo'n game moet je vertalen, tijdens het draaien met een emulator of vooraf, zoals XenonRecomp die PowerPC omzet naar C++. Herinner je de static recompilation van daarnet.

De Xbox Series heeft een AMD Zen 2-processor. Dat is x86-64, dezelfde instructieset als je laptop. Het Xbox-programma is zelfs een gewoon Windows-programmabestand, een PE-bestand. De machinecode moet je dus helemaal niet vertalen: je laadt ze in het geheugen en springt erin.

Wil dat zeggen dat het makkelijk is? Nee. Het werk verschuift naar vier andere plaatsen. Eén: het besturingssysteem van de Xbox en zijn bibliotheken, de GDK, moet je nabootsen, net zoals Wine Windows nabootst. Dat heet high-level emulation. Twee: de code voor de grafische kaart is voorgecompileerd voor de AMD-chip van de console. Daar komen we op terug. Drie: op de console delen processor en grafische kaart hetzelfde geheugen, op een pc niet. En vier: dezelfde instructieset is niet dezelfde machine. De game gebruikt twee instructies, insertq en extrq, die enkel AMD-processoren hebben. Op een Intel-processor of op een Mac crasht het programma daar, tenzij je die instructies opvangt en nabootst. De game reserveert ook twee keer 24 gigabyte adresruimte.

Rechts een terminologieles. Leonida noemde zichzelf een native pc-recompilatie. Maar er werd niets gerecompileerd: de CPU-code draait zoals ze is. Het is eerder een Wine voor de Xbox. Ironisch genoeg had dezelfde maker eerder wel een echte static recompiler geschreven, Hookshot, die ARM64-code van een Switch-game vertaalt naar C. Woorden in een README zijn claims, geen feiten.""",
["PS3 (Cell) en Xbox 360 (Xenon): PowerPC, big-endian → elke instructie vertalen",
 "Xbox Series: Zen 2, x86-64, PE-bestand → CPU-code draait zoals ze is",
 "Werk verschuift: systeem-API's (HLE), GPU-code, geheugenmodel, kleine ISA-verschillen (SSE4a)",
 "Zelfde ISA ≠ zelfde machine: insertq/extrq ontbreken op Intel en Rosetta",
 "'Recompilation' klopt niet: eerder Wine voor de Xbox; Hookshot (ARM64 → C) is echte recomp",
 "→ Hoe draai je een Xbox-exe op Windows?"],
    bron='github.com/ProjectLeonida/Mandy-MacOS (INTERFACES.md); github.com/ItsNotRexed/Hookshot; Notebookcheck (22/11/2026)', case='Games'))

na('case-gta6-isa', slide('case-gta6-loader', 'Een Xbox-programma laden op Windows',
    row(col(code('''
// Voor elke import "dll!functie" van de game,
// in deze volgorde (vereenvoudigd):
fn resolve(dll: &str, functie: &str) -> Adres {
    eigen_hle(dll, functie)            // 1. zelf nagebouwd
        .or(host_dll(dll, functie))    // 2. echte Windows-DLL
        .or(game_dll(dll, functie))    // 3. DLL uit de game
        .unwrap_or(stub(functie))      // 4. stub: meldt de naam
}''', 'rust', 25),
            card('De stub is black-box onderzoek', 'Roept de game een functie aan die nog niet bestaat, dan **noemt de stub haar naam**. Zo leert het project welke Xbox-functie het volgende moet nabouwen.', size=29), flex='1.3'),
        col(h3('Wat er nagebootst wordt', 33),
            ul(['**Loader**: PE-bestand inlezen, imports koppelen, exceptions via `.pdata`',
                '**Xbox-systeem**: geheugen (XMem), bestanden, controller, `xgameruntime.dll`',
                '**Online diensten**: antwoorden "als een **offline console**"',
                '**Graphics**: D3D12.X (Xbox) → gewone D3D12 of Vulkan'], size=29)), gap=44)
    + p('Herken je het? Dezelfde aanpak als **Wine** en de Photoshop-installer: functies nabouwen op basis van wat het programma **vraagt**.', 32, ROOD),
"""Hoe laat je een Xbox-programma draaien op Windows? Het beste overzicht komt uit een project dat nog online staat, blackbebec, met uitgebreide documentatie.

Een programma gebruikt functies uit bibliotheken: de imports. Een Windows-programma vraagt bijvoorbeeld om een functie uit kernel32.dll. Een Xbox-programma vraagt om functies die enkel op de Xbox bestaan. De loader overloopt voor elke import vier mogelijkheden, in volgorde. Eén: heeft het project die functie zelf nagebouwd? Dan die. Twee: bestaat ze in een echte Windows-bibliotheek, en mag dat? Dan die. Drie: zit ze in een bibliotheek die bij de game meegeleverd is? Dan die. En vier: anders een stub, een lege functie die bij aanroep de naam meldt.

Die vierde stap is slimmer dan hij lijkt. Je hoeft niet vooraf te weten welke van de duizenden Xbox-functies de game nodig heeft. Je start de game, en telkens hij een functie aanroept die nog niet bestaat, krijg je de naam. Dat is je takenlijst. Dat is black-box reverse engineering: je leert van het gedrag, niet uit de code.

Rechts wat er allemaal nagebootst wordt. De loader leest het PE-bestand en koppelt de imports, en gebruikt de pdata-sectie voor exceptions: dezelfde tabel die XenonRecomp gebruikte om functies te vinden. Dan het systeem van de Xbox: het eigen geheugenbeheer, bestanden, de controller, de game-runtime. Online diensten antwoorden alsof de console offline is: zo kan je niet online spelen, maar crasht de game ook niet. En de grafische laag: de Xbox gebruikt een eigen variant van Direct3D 12, D3D12.X, die vertaald wordt naar de gewone D3D12 of naar Vulkan.

Herken je het? Het is precies de methode van Wine en van de Photoshop-installer onder Linux die we zagen: je bouwt functies na op basis van wat het programma vraagt, zonder de originele implementatie te bekijken.""",
["Imports oplossen in 4 stappen: eigen HLE → Windows-DLL → game-DLL → stub",
 "Stub meldt de naam van een ontbrekende functie → takenlijst; black-box",
 ".pdata voor exceptions (zelfde tabel als XenonRecomp)",
 "Nagebootst: XMem, bestanden, controller, xgameruntime; online = 'offline console'",
 "D3D12.X → D3D12 of Vulkan",
 "Zelfde methode als Wine en de Photoshop-installer",
 "→ Het echte werk: de grafische kaart"],
    bron='github.com/fxceless/blackbebec (docs/architecture.md); XCL-beschrijving (GitHub API, 20/11/2026)', case='Games'))

na('case-gta6-loader', slide('case-gta6-gpu', 'Het echte werk: 26.503 shaders en gedeeld geheugen',
    flow(card('RDNA2-machinecode', 'Voorgecompileerd voor de **GPU van de console**', size=28),
         card('Disassembleren', 'Naar een eigen **tussentaal** (SSA)', size=28),
         card('Vertalen', 'Naar **DXIL** (D3D12) of **SPIR-V** (Vulkan)', size=28),
         card('Driver van je pc', 'Compileert voor **jouw** kaart', size=28))
    + row(col(h3('Waarom zelfs op een AMD-kaart?', 32),
              p('"The Windows driver takes **no raw code**, the two generations differ." Bovendien: 21.545 shaders rekenen met **64 lanes** tegelijk, NVIDIA-kaarten met 32.', 29),
              h3('Gedeeld geheugen', 32),
              p('Op de console delen CPU en GPU het geheugen. Op de pc moet elke schrijfactie **opgemerkt en gekopieerd** worden. Frametijd: **280 ms → 46–65 ms**; 40–46 GB RAM.', 29), flex='1.1'),
          col(h3('Fouten die je pas ziet als je speelt', 32),
              rood('Boten zinken', 'De GPU schreef de hoogtekaart van de zee, maar niemand kopieerde ze terug naar de CPU. De fysica zag geen water.', size=28),
              rood('Wazige reflecties', 'De `Log` van DXIL rekent in **basis 2**, die van de console niet.', size=28),
              card('Geldig ≠ juist', 'Alle 26.503 vertaalde shaders van Leonida **passeerden de validator**. Die controleert de vorm, niet het resultaat.', size=28)), gap=44),
"""Hier zit het echte werk, en het is bijna een herhaling van de hele les.

Een shader is een klein programma voor de grafische kaart. Op een pc lever je shaders in een tussentaal, en de driver compileert ze voor jouw kaart. Een console heeft altijd dezelfde chip, dus worden de shaders vooraf gecompileerd naar machinecode van die chip: AMD RDNA2. GTA VI heeft er 26.503. Die moet je dus disassembleren, zoals we met gewone machinecode deden, vertalen naar een tussentaal die een pc-driver begrijpt, DXIL voor Direct3D of SPIR-V voor Vulkan, en dan compileert de driver ze opnieuw. Ook hier: een eigen tussentaal in het midden, net als de HIR en MIR van de Rust-compiler.

Waarom zelfs op een AMD-kaart? Je zou denken dat die de code rechtstreeks kan uitvoeren. Maar de Windows-driver aanvaardt geen ruwe machinecode, en de generaties verschillen. Bovendien rekent het grootste deel van de shaders met 64 lanes tegelijk, terwijl NVIDIA-kaarten met 32 werken. Dat moet je nabootsen.

Dan het geheugen. Op de console delen processor en grafische kaart hetzelfde geheugen. Op je pc niet. Alles wat de ene schrijft en de andere leest, moet je opmerken en kopiëren. Dat is het grootste prestatieprobleem. In blackbebec daalde de tijd per beeld van 280 milliseconden naar 46 tot 65, nog altijd veel te traag, en het gebruikt 40 tot 46 gigabyte werkgeheugen.

Rechts mijn favoriete deel: de fouten. Boten zonken. De grafische kaart berekende de hoogte van de golven, maar die gegevens werden nooit teruggekopieerd naar het werkgeheugen, dus de fysica van de game zag geen water. Reflecties waren wazig, omdat de logaritme in DXIL in basis twee rekent en die van de console niet. Eén klein semantisch verschil, zoals de decompilerfout die we eerder zagen.

En onderaan de belangrijkste les. Leonida meldde trots dat alle 26.503 vertaalde shaders de validator passeerden. Maar een validator controleert of de code geldig is, niet of ze hetzelfde doet. Geldig is niet hetzelfde als juist. Dat is precies het verschil tussen een decompiler die compileerbare code geeft en een die correcte code geeft.""",
["RDNA2-machinecode → disassembleren → eigen tussentaal → DXIL/SPIR-V → driver",
 "Ook op AMD: driver neemt geen ruwe code; 21.545 shaders wave64 vs 32 bij NVIDIA",
 "Gedeeld geheugen op console, gesplitst op pc → kopiëren; 280 → 46–65 ms, 40–46 GB",
 "Boten zinken: GPU-hoogtekaart nooit terug naar CPU; Log in basis 2",
 "Leonida: alle shaders door de validator = geldig, niet juist",
 "→ Hoe ver kwamen ze echt?"],
    bron='github.com/fxceless/blackbebec (docs/findings.md, 04/12/2026); Notebookcheck (22/11/2026)', case='Games'))

na('case-gta6-gpu', slide('case-gta6-claims', 'Hoe ver kwamen ze? Wie zegt wat?',
    tabel(['Project', 'Bewering', 'Wie zegt het?'],
          [['Leonida', 'Openingsbeelden en eerste instellingen, dan een **zwart scherm**', 'Beelden van het project'],
           ['VIctory', '"Run GTA VI from first boot **into the world**"', 'Commitbericht'],
           ['VIctory-NVIDIA', '26–30 fps op een RTX 5070, **met** DLSS-framegeneratie', 'De maker zelf'],
           ['blackbebec', '6–14 fps in de open wereld (RTX 4070)', 'De maker zelf (4/12)'],
           ['VIa (macOS)', '± 2 fps op een M4 Pro; 16 uur om shaders te vertalen', 'De maker zelf'],
           ['Xbox2Windows', '851 van 12.101 pixel shaders geverifieerd; "Full-game startup is **unverified**"', 'De maker zelf']], [20, 54, 26], 27)
    + row(card('Agents', 'Mandy: "developed by **automated workers** under a lead". Een analyse claimt 9.404 PR\'s in 71 uur, Claude Code het vaakst vermeld.', size=28),
          rood('Nep', 'Een virale "port"-video bleek **GTA V**-beelden. Nep-repo\'s verspreidden malware: ClickFix, 51 nepports in de *TrojanPony*-campagne.', size=28), gap=28, align='stretch'),
"""Hoe ver kwamen ze echt? Dit is de slide waar je kritisch denken moet aanzetten. Kijk naar de derde kolom: wie zegt het?

Leonida toonde beelden van de openingssequentie en de eerste instellingen, en daarna een zwart scherm. VIctory heeft een commit met als boodschap: GTA VI draaien van de eerste start tot in de wereld. Een commitbericht is een bewering, geen bewijs. VIctory-NVIDIA claimt 26 tot 30 beelden per seconde op een RTX 5070, maar met framegeneratie, wat betekent dat een groot deel van die beelden door de grafische kaart gegokt wordt. Blackbebec meldt 6 tot 14 beelden per seconde. De macOS-versie haalt ongeveer 2 beelden per seconde en heeft 16 uur nodig om de shaders te vertalen. En het eerlijkste project, Xbox2Windows, schrijft letterlijk: het opstarten van de volledige game is niet geverifieerd.

Al die cijfers komen van de makers zelf. Geen enkel onafhankelijk medium heeft ze nagemeten.

Linksonder: agents. De opvolger van Leonida schrijft in zijn eigen README dat de code ontwikkeld wordt door geautomatiseerde workers onder een leider. Een analyse die de Daily Caller aanhaalt, telde 9.404 pull requests in 71 uur, met Claude Code als meest vermelde tool. Dat laatste is niet onafhankelijk gecontroleerd. Wat wel duidelijk is: met agents kan een community in dagen doen wat vroeger maanden duurde. Of het resultaat juist is, is een andere vraag, zoals de validator ons leerde.

En rechtsonder de keerzijde van de hype. Een virale video van een werkende port bleek samengesteld uit beelden van GTA V. En criminelen maakten nep-repositories die een GTA VI-port beloofden. Bitdefender vond er twee die bezoekers een PowerShell-commando lieten plakken, de ClickFix-truc. Een campagne die TrojanPony genoemd werd, maakte 487 repositories, waaronder 51 nepports, met een programma dat wachtwoorden steelt. Dezelfde campagne verspreidde ook kwaadaardige skills voor coding-agents.

Onthoud de drie vragen uit de conclusie. Wie zegt dit? Over welk bestand? En hoe controleer ik het? En voer nooit zomaar een repository uit omdat hij belooft wat je graag wil.""",
["Leonida: opening, dan zwart scherm; VIctory: commit 'into the world'",
 "VIctory-NVIDIA 26–30 fps mét framegeneratie; blackbebec 6–14; macOS ± 2 fps",
 "Xbox2Windows: 'Full-game startup is unverified'; alles zelf gerapporteerd",
 "Agents: Mandy 'automated workers'; 9.404 PR's in 71 u (ongecontroleerd)",
 "Nep: video met GTA V-beelden; ClickFix-repo's; TrojanPony 487 repos, 51 nepports",
 "Wie zegt dit, over welk bestand, hoe controleer ik het?",
 "→ Hoe reageerde Take-Two?"],
    bron='READMEs en commits op GitHub (05/12/2026); Daily Caller (25/11); Bitdefender (26/11); PC Guide; XDA', case='Games'))

na('case-gta6-claims', slide('case-gta6-dmca', 'Take-Two slaat terug',
    row(groot_getal('22', '**DMCA-notices** van Take-Two (24/11 tot 3/12)', size=110),
        groot_getal('± 13.900', 'repositories uitgeschakeld, vooral **forks**', size=110),
        groot_getal('0', '**tegenvorderingen** (5/12)', size=110), gap=40)
    + row(col(rood('Take-Two', '"…**decompile, translate, and recompile** these leaked console binaries into an unauthorized, functioning PC build of Grand Theft Auto VI **prior to Take-Two\'s commercial release**."', size=28),
              rood('Over "breng je eigen bestanden mee"', '"This is **intentionally misleading**…"', size=28), flex='1.1'),
          col(groen('GitHub', 'Onvoldoende info voor een geldige **omzeilingsclaim** (§ 1201), wél "other valid **copyright** claim(s)".', size=28),
              card('Wat was het bewijs?', 'Geen gamecode, maar **READMEs**, commitberichten, **screenshots** en creditbestanden die VIctory noemen.', size=28)), gap=32, align='stretch'),
"""Hoe reageerde Take-Two? Met 22 DMCA-verzoeken aan GitHub in tien dagen. Samen werden bijna 13.900 repositories uitgeschakeld, vooral forks. Tegenvorderingen: nul.

Lees de woorden van Take-Two. De projecten zouden gelekte console-binaries decompileren, vertalen en opnieuw compileren tot een ongeautoriseerde, werkende pc-versie van GTA VI, voor de commerciële release van Take-Two. Dat laatste is opvallend. Er is officieel geen pc-versie aangekondigd, maar in een juridisch document spreekt Take-Two over zijn eigen commerciële release.

Veel projecten zeiden: wij leveren geen bestanden van de game, je moet je eigen bestanden meebrengen. Take-Two noemt dat opzettelijk misleidend: de timing en de focus op GTA tonen dat die bestanden enkel de gelekte kunnen zijn. Dezelfde redenering gebruikte Take-Two een week eerder tegen WebAssembly-ports van GTA V.

Rechts de reactie van GitHub, en die is juridisch interessant. Take-Two beweerde ook dat de projecten een technische beveiliging omzeilen, wat onder paragraaf 1201 van de DMCA valt. GitHub schreef bij bijna elk verzoek: we vonden onvoldoende informatie voor een geldige omzeilingsclaim, maar wel andere geldige auteursrechtclaims. Met andere woorden: in de repositories zat geen tool die de versleuteling van de Xbox kraakt. Ze werden verwijderd omdat ze afgeleide werken zouden zijn van GTA VI, of het verspreiden ervan vergemakkelijkten.

En wat was het bewijs? Opvallend genoeg nooit gamecode. Take-Two citeerde READMEs, commitberichten, screenshots uit de game, en creditbestanden die naar VIctory verwezen. De ontwikkelaars van XCL zeggen dat hun laag geen code van Microsoft of Rockstar bevat. Een tool kan dus offline gaan door wat erover gezegd wordt, niet enkel door wat erin zit.

Nog een detail. GitHub zelf promootte op X een vergelijkbaar project voor de PlayStation 5, AnyPS5, met de vraag of het veranderen van waar games draaien een juridische grens overschrijdt. De post werd snel en zonder uitleg verwijderd. AnyPS5 staat nog online: het vertaalt geen gelekte build, je gebruikt je eigen spellen.""",
["22 notices in 10 dagen; ± 13.900 repos (forknetwerken); 0 tegenvorderingen",
 "Take-Two: 'decompile, translate, and recompile' … 'prior to Take-Two's commercial release'",
 "'Breng je eigen bestanden mee' = 'intentionally misleading'",
 "GitHub: § 1201-omzeiling onvoldoende, wél auteursrecht → geen kraaktool in de repos",
 "Bewijs: READMEs, commits, screenshots, credits; geen gamecode",
 "GitHub promootte AnyPS5 op X en wiste de post",
 "→ Wat leren we eruit?"],
    bron='github.com/github/dmca: 2026-11-24-take-two.md, 2026-12-01-take-two*.md, 2026-12-03-take-two*.md; Windows Latest (28/11)', case='Games'))

na('case-gta6-dmca', slide('case-gta6-les', 'Wat leert GTA VI ons?',
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">'
    + card('Bescherming', 'Retail-Xbox-games zijn versleuteld en niemand kon ze dumpen. Het lek kwam **om** de beveiliging heen, uit de keten. Wat je levert, kan uitlekken.', size=30)
    + card('Techniek', 'Zelfde ISA = de CPU is het makkelijke deel. Het werk zit in **API\'s, GPU-code en geheugen**. Geldig ≠ juist.', size=30)
    + rood('Recht', 'Art. 5(3) en 6, en de interoperabiliteitsuitzondering in de VS, vragen een **rechtmatig verkregen** exemplaar. Een gelekte build valt erbuiten. Vergelijk: Zelda 64 Recompiled en AnyPS5 vragen **je eigen** game.', size=30)
    + card('Verificatie en AI', 'Agents leveren duizenden pull requests per dag, maar de claims zijn **zelf gerapporteerd**. En de hype trekt malware aan.', size=30)
    + '</div>',
"""Wat leert GTA VI ons? Vier dingen, en ze sluiten aan bij de delen van de les.

Bescherming. Xbox-games zijn op de console versleuteld, en volgens XDA is er geen bekende manier om recente Xbox Series-games te dumpen. De beveiliging werd dus niet gekraakt. Het lek kwam eromheen, vermoedelijk ergens uit de keten van ontwikkeling of certificatie. Dat is de les van deel zes in het kwadraat: wat je levert, ligt bij de aanvaller, en soms ligt het er zelfs voor je het levert.

Techniek. Omdat de processor dezelfde is, is de CPU het makkelijke deel. Het werk zit in de systeemfuncties, de code voor de grafische kaart en het geheugenmodel. En de shaders leerden ons: geldig is niet hetzelfde als juist.

Recht. Artikel 5, lid 3 en artikel 6 van de Softwarerichtlijn beschermen de rechtmatige gebruiker. In de VS geldt hetzelfde voor de uitzondering voor interoperabiliteit in de DMCA, en Sega en Connectix hadden hun exemplaren ook gewoon gekocht. Een gelekte build van een game die nog niet uit is voor pc, valt overal buiten die uitzonderingen. Vergelijk met Zelda 64 Recompiled en AnyPS5: die vragen dat je je eigen exemplaar gebruikt, en staan nog online. In het deel over recht komen we hierop terug.

Verificatie en AI. Agents laten een community duizenden pull requests per dag maken. Maar bijna elke bewering over hoe ver ze staan, komt van de makers zelf. En waar hype is, is malware.

Ook Take-Two zelf is geen onbekende in deze les: het daagde in 2021 de makers van re3 en reVC voor de rechter, de reconstructies van GTA III en Vice City. Daarover straks meer.""",
["Bescherming: retail niet te dumpen; lek kwam uit de keten",
 "Techniek: CPU makkelijk, werk in API's, GPU, geheugen; geldig ≠ juist",
 "Recht: 5(3)/6 en § 1201(f) vragen een rechtmatig exemplaar; gelekte build valt erbuiten",
 "Vergelijk: Zelda 64 Recompiled, AnyPS5 = eigen game, staan nog online",
 "Verificatie: claims zelf gerapporteerd; hype trekt malware aan",
 "→ Deel 7: de tooling"],
    bron='XDA Developers (12/2026); heise (11/2026); Richtlijn 2009/24/EG; 17 U.S.C. § 1201(f)', case='Games'))
