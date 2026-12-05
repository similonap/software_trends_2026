"""Slides deel C: praktijkcases uit games en Adobe-software.

Elke case staat als (na_id, slide): bouw.py voegt de slide in direct na de slide met id na_id.
Case-slides hebben een blauw label "CASE" rechtsboven: context, geen examenstof.
Stand van zaken: 4 december 2026. Bronnen staan op elke slide en in de cursustekst.
"""
from helpers import *

C = []


def na(sid, s):
    C.append((sid, s))


# ------------ intro ------------
na('voorbeeld', slide('case-intro', 'Reverse engineering in het wild',
    p('Geen labo-oefening: dit gebeurt elke dag, in games en in software die je kent.', 36)
    + '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">'
    + card('GTA Online', 'Een speler maakt de laadtijd **70% korter** met een profiler en een debugger. Rockstar betaalt hem.', size=33)
    + card('Super Mario 64', 'Fans schrijven de broncode opnieuw tot ze **byte per byte** dezelfde game opleveren.', size=33)
    + card('Denuvo', 'Wat levert drie maanden **kopieerbeveiliging** op? Een econoom rekende het uit.', size=33)
    + card('Flash', 'Adobe stopte ermee. Vrijwilligers herbouwden de speler in **Rust en WebAssembly**.', size=33)
    + card('Photoshop op Linux', 'Windows nabootsen **zonder** Windows te decompileren.', size=33)
    + card('Snowboard Kids', 'Een Nintendo 64-game volledig gedecompileerd **met AI-agents**, in 84 dagen.', size=33)
    + '</div>' + spacer()
    + p('Een blauw label **CASE** rechtsboven: zo ziet een begrip eruit in de praktijk. Context, geen examenstof.', 32, '#595959'),
"""Voor we de theorie induiken, een belofte: dit is geen droog onderwerp uit een handboek. Reverse engineering gebeurt elke dag, en vaak in software die jullie kennen.

Zes voorbeelden die in de loop van de les terugkomen. Een speler die zich ergerde aan zes minuten laadtijd in GTA Online en met een profiler en een debugger de fout vond, waarna Rockstar hem tienduizend dollar betaalde. Fans die de broncode van Super Mario 64 opnieuw schreven, zo precies dat de originele compiler er exact dezelfde bytes van maakt. Een econoom die uitrekende wat kopieerbeveiliging in games echt oplevert. Flash, dat Adobe eind 2020 uitschakelde, en dat vrijwilligers herbouwden in Rust en WebAssembly, twee onderwerpen uit eerdere lessen. Linux-gebruikers die de installer van Photoshop aan de praat kregen zonder één regel Windows-code te bekijken. En een ontwikkelaar die met AI-agents een volledige Nintendo 64-game decompileerde in 84 dagen.

Elke case koppelen we aan een begrip uit de les. Je herkent ze aan het blauwe label CASE rechtsboven. Ze zijn context: je moet de cijfers niet van buiten kennen, wel het begrip dat ze illustreren. Krijg je minder tijd, dan zijn dit de slides die je kan overslaan.""",
["Zes cases die terugkomen: GTA Online, Mario 64, Denuvo, Flash, Photoshop op Linux, Snowboard Kids",
 "Blauw CASE-label = context bij een begrip, geen examenstof",
 "Tijd krap? Case-slides kan je overslaan",
 "→ Eerst: de basis van Rust"], case='Overzicht'))

# ------------ deel 1: strip ------------
na('build-strip', slide('case-diablo', 'Strip vergeten: hoe Diablo terugkwam',
    tijdlijn([('1996', 'Blizzard brengt **Diablo** uit voor Windows'),
              ('1998', 'De Japanse **PlayStation**-versie bevat per ongeluk een **symboolbestand**'),
              ('2018', '**Devilution**: broncode die een **byte-identieke** Diablo 1.09b oplevert'),
              ('2025', '**DevilutionX** 1.5.5: moderne port voor Linux, macOS, consoles')], size=27)
    + row(card('Wat stond er in het symboolbestand?', 'Bestandsnamen, functies, structs en variabelen: alle **naamkaartjes** van daarnet. En in de pc-versie zat een **debugbuild** verstopt.', size=33),
          rood('Waarom is dat zo veel waard?', 'Strip verandert geen instructie, maar **namen en types raden** kost maanden. Hier kon je ze opzoeken.', size=33), gap=32, align='stretch')
    + groen('Les voor jou', 'Eén vergeten `.pdb`, `.dSYM` of source map in een release maakt al je strippen ongedaan. Controleer wat je **echt** levert.', size=33, flex='none'),
"""We zagen net dat strip enkel de naamkaartjes verwijdert. Hoeveel die naamkaartjes waard zijn, toont Diablo.

Diablo verscheen in 1996 voor Windows. Twee jaar later bracht een Japanse uitgever een PlayStation-versie uit. Op die schijf stond per ongeluk een symboolbestand: de bestandsnamen, de functienamen, de structs en de variabelen van de broncode. En in de pc-versie zelf bleek een debugbuild verstopt te zitten, in een archief binnen een archief.

Met die informatie hoefden fans niet te raden hoe een functie of een veld heette: ze konden het opzoeken. Het project Devilution reconstrueerde zo de broncode, zo precies dat ze met de oude Microsoft-compiler een byte-identieke Diablo 1.09b oplevert. DevilutionX bouwt daarop verder: een moderne versie die draait op Linux, macOS en consoles. De spelbestanden moet je wel zelf hebben, uit je eigen exemplaar.

Wat is de les? Strippen is goedkope hygiëne, maar het helpt enkel als je overal stript. Eén vergeten debugbestand, een pdb op Windows, een dSYM op macOS of een source map bij JavaScript, en al je werk is ongedaan. Kijk dus naar wat je echt levert, niet naar wat je denkt te leveren. Dat is ook waarom game-uitgevers zo vaak in het nieuws komen met per ongeluk meegeleverde debugbuilds.""",
["Diablo 1996; PlayStation-versie 1998 met symboolbestand; debugbuild verstopt in de pc-versie",
 "Namen en types opzoeken in plaats van maanden raden",
 "Devilution: byte-identieke 1.09b; DevilutionX: moderne port (eigen spelbestanden nodig)",
 "Les: één vergeten .pdb, .dSYM of source map maakt strippen ongedaan",
 "→ Deel 2: wat is reverse engineering?"],
    bron='github.com/diasurgical/devilution (README); DevilutionX-releases', case='Games'))

# ------------ deel 2: werkwijze ------------
na('kb-werkwijze', slide('case-gta', 'GTA Online: de zes stappen in het echt',
    row(col(tabel(['Stap', 'Wat t0st deed (februari 2021)'],
                  [['1. Triage', 'Laden duurt ± **6 minuten**; één CPU-kern staat op 100%'],
                   ['2. Oriëntatie', 'Een **sampling profiler**: waar staat de processor het vaakst? Eerst het ingepakte spel uit het geheugen dumpen'],
                   ['3. Inzoomen', 'Twee hete functies, bekeken in een **disassembler** en **x64dbg**'],
                   ['4. Begrijpen', 'Een JSON van **10 MB** (± 63.000 items). `sscanf` roept per stukje `strlen` op de **hele rest** op; elk item wordt met **alle vorige** vergeleken'],
                   ['5. Toetsen', 'Beide functies vervangen met een **hook**: 1 min 50 s'],
                   ['6. Vastleggen', 'Blogpost met metingen. Rockstar betaalt **$10.000** en patcht zelf']], [22, 78], 28), flex='1.7'),
        col(groot_getal('−69%', 'laadtijd, zonder de broncode', size=104),
            groot_getal('O(n²)', 'twee keer kwadratisch werk op 10 MB tekst', size=104),
            groot_getal('$10.000', 'bug bounty, "als uitzondering"', size=104), gap=28), gap=48),
"""Dit is de mooiste case om de zes stappen in het echt te zien. Februari 2021. GTA Online laadt al jaren ongeveer zes minuten. Een speler die zichzelf t0st noemt, is het beu en gaat op onderzoek, zonder broncode.

Stap één, triage. Tijdens het laden staat één processorkern op honderd procent. Het netwerk of de schijf is dus niet de oorzaak: het spel is aan het rekenen.

Stap twee, oriëntatie. Hij gebruikt een sampling profiler. Die kijkt honderden keren per seconde waar de processor op dat moment bezig is. Het spel is wel ingepakt en beschermd, dus eerst dumpt hij het uitgepakte programma uit het geheugen. Dynamische analyse helpt hier de statische.

Stap drie, inzoomen. De profiler wijst twee functies aan. Die bekijkt hij in een disassembler en in de debugger x64dbg.

Stap vier, begrijpen. Het spel leest een JSON-bestand van tien megabyte: de catalogus van de winkel, ongeveer 63.000 items. Het parsen gebeurt met sscanf, en die roept bij elk stukje strlen op, op de volledige rest van de tien megabyte. Dat is kwadratisch werk. Daarna wordt elk nieuw item lineair vergeleken met alle vorige items om dubbels te vinden, in plaats van met een hashtabel. Ook kwadratisch, en er waren zelfs geen dubbels.

Stap vijf, toetsen. Hij schrijft een kleine DLL die beide functies onderschept met een hook en vervangt door een snelle versie. Laadtijd: één minuut vijftig. Bijna zeventig procent sneller.

Stap zes, vastleggen. Hij schrijft alles op in een blogpost, met metingen. Rockstar betaalt tienduizend dollar uit zijn bug bounty, uitdrukkelijk als uitzondering, want dat programma is eigenlijk voor beveiligingslekken. Een paar weken later volgt een officiële patch.

Vraag aan de zaal: welke van de zes stappen kostte hier het meeste denkwerk? Bijna altijd stap twee en drie: weten waar je moet kijken.""",
["Triage: één kern op 100% → het spel rekent",
 "Oriëntatie: sampling profiler; eerst het ingepakte spel uit het geheugen dumpen",
 "Begrijpen: sscanf → strlen op 10 MB per stukje; dubbelcontrole lineair → twee keer O(n²)",
 "Toetsen: hook in een DLL → 6 min naar 1 min 50 (−69%)",
 "Vastleggen: blog; Rockstar $10.000 'als uitzondering' + patch (maart 2021)",
 "→ Hoe ziet dat eruit voor ons C-programma?"],
    bron='nee.lv, "How I cut GTA Online loading times by 70%" (28/02/2021); Game Developer (15/03/2021)', case='Games'))

# ------------ deel 3: matching ------------
na('kb-verlies', slide('case-matching', 'Matching decompilation: Super Mario 64',
    flow(card('1. C schrijven', 'met de hand, of een eerste versie via **m2c**', size=30),
         card('2. Originele compiler', '**IDO** van SGI, met dezelfde vlaggen', size=30),
         card('3. Vergelijken', '**decomp.me**, asm-differ: byte per byte', size=30),
         groen('4. Match?', 'ja: volgende functie; nee: herschrijf de C', size=30))
    + row(col(h3('Waarom lukte het net bij Mario 64?', 36),
              tabel(['Versie', 'Vlaggen', 'Matchen'],
                    [['Japan, VS (1996)', '`-g`: **niet** geoptimaliseerd', 'Bijna één-op-één met de C'],
                     ['Europa, Shindou, iQue', '`-O2`', 'Veel moeilijker']], [32, 36, 32], 29),
              p('Met **decomp-permuter** probeert een programma willekeurige herschrijvingen tot het past.', 29, '#595959')),
          col(rood('Een programma, of het programma?', 'Matching levert broncode die **exact dezelfde bytes** geeft. De **namen** en het commentaar zijn wel verzonnen.', size=30),
              card('Nintendo, mei 2020', 'Takedowns tegen de **pc-port** en video\'s. De broncode, die je eigen ROM nodig heeft, bleef online.', size=30)), gap=44),
"""Op de vorige slide zeiden we: een decompiler geeft een programma dat past, niet het programma. Kan je dan nooit het originele programma terugvinden? Fans van Nintendo 64-games bewijzen dat het in één speciaal geval wel kan. Dat heet matching decompilation.

Het idee: je schrijft C-code, je compileert ze met exact dezelfde compiler als de originele ontwikkelaars, met dezelfde vlaggen, en je vergelijkt het resultaat byte per byte met de originele game. Klopt elke byte, dan heb je een match. Klopt het niet, dan pas je de C aan en probeer je opnieuw. Voor de Nintendo 64 is dat IDO, de compiler van Silicon Graphics, die oorspronkelijk op werkstations draaide.

De tools: m2c maakt een eerste ruwe versie van de C. Op decomp.me zie je live hoeveel je code nog afwijkt. En decomp-permuter probeert automatisch willekeurige herschrijvingen: een extra tijdelijke variabele, een ander type, een if in plaats van een vraagteken-dubbelpunt. Dezelfde betekenis in C kan andere bytes geven, dus je moet niet enkel nabootsen wat het programma doet, maar ook hoe de compiler denkt.

Waarom lukte dit net bij Super Mario 64, al in 2019? Kijk naar de tabel. De Japanse en Amerikaanse versie werden gecompileerd zonder optimalisatie. Denk terug aan de keten van vertalers: zonder optimalisatie blijft de vorm bewaard, en volgt de machinecode de C bijna regel per regel. De latere versies met O2 waren veel moeilijker.

Let op wat matching niet terugbrengt: de namen van functies en variabelen, het commentaar, de bestandsindeling. Die zijn verzonnen door de fans. Het is dus een programma dat exact dezelfde bytes oplevert, met andere namen.

En de reactie? In mei 2020 verscheen een pc-versie, gebouwd op die broncode. Nintendo liet de verspreide versies en video's offline halen. De broncode zelf bleef staan: ze bevat geen afbeeldingen of geluiden, die haal je uit je eigen ROM. Dat patroon komt op het einde van de les terug.""",
["Matching: C schrijven → originele compiler (IDO) → byte per byte vergelijken → herschrijven",
 "Tools: m2c (eerste versie), decomp.me (live verschil), decomp-permuter (willekeurig herschrijven)",
 "Mario 64 JP/US: -g = niet geoptimaliseerd → vorm bewaard; EU met -O2 veel moeilijker",
 "Wel dezelfde bytes, niet dezelfde namen of commentaar",
 "Nintendo 2020: pc-port offline, broncode (zonder assets) bleef",
 "→ Zeven concrete moeilijkheden"],
    bron='github.com/n64decomp/sm64 (Makefile); decomp-permuter (README); TorrentFreak (08/05/2020)', case='Games'))

na('moeilijkheden', slide('case-recomp', 'Static recompilation: dezelfde moeilijkheden',
    tabel(['Aanpak', 'Wat gebeurt er?', 'Resultaat'],
          [['Emulatie', 'De hele console nabootsen **tijdens het draaien**', 'Werkt voor alles, kost rekenkracht'],
           ['Static recompilation', 'Elke instructie **vooraf** vertalen naar C, dan native compileren', 'Snel en native, maar **onleesbaar**'],
           ['Decompilation', 'Mensen schrijven **leesbare** broncode', 'Begrijpbaar, maar maanden werk']], [24, 46, 30], 29)
    + row(col(code('''
// MIPS-instructie in de ROM:  addiu $r4, $r4, 0x20
ctx->r4 = ADD32(ctx->r4, 0X20);   // C van N64Recomp''', 'c', 25),
              card('In de praktijk', '**Zelda 64: Recompiled** (Majora\'s Mask, mei 2024) en **Sonic Unleashed Recompiled** (Xbox 360, maart 2025): widescreen, hoge fps, mods. Eigen ROM of schijf nodig.', size=29), flex='1.2'),
          col(h3('Wat XenonRecomp moest oplossen', 34),
              ul(['**Function boundaries** (2): gelezen uit de `.pdata`-sectie',
                  '**Indirect jumps** (5): jump tables herkennen aan `mtctr` + `bctr`',
                  '**Virtual calls**: via een hashtabel tijdens het draaien',
                  '**Big-endian**: elke load en store draait de bytes om'], size=29)), gap=44),
"""Een recente trend in de gamewereld toont dat de zeven moeilijkheden geen theorie zijn. Static recompilation.

Eerst het verschil met twee dingen die je al kent. Een emulator bootst de hele console na terwijl het spel draait. Dat werkt voor bijna alles, maar kost veel rekenkracht. Decompilatie, zoals bij Mario 64, levert leesbare broncode, maar kost jaren mensenwerk. Static recompilation zit ertussen. Een programma vertaalt elke instructie vooraf naar C, en die C compileer je met een gewone compiler tot een native programma voor je pc.

Linksonder een voorbeeld van N64Recomp. Eén MIPS-instructie, addiu, tel 0x20 op bij register r4, wordt één regel C. Het register is een veld in een struct geworden. Dat is correct, maar niemand zou het leesbaar noemen: het is een vertaling, geen reconstructie, net als bij een disassembler.

Het resultaat: Zelda Majora's Mask draait sinds mei 2024 als echt pc-programma, met widescreen en hoge framerates. Sonic Unleashed, een Xbox 360-game, volgde in maart 2025. In beide gevallen moet je de game zelf bezitten.

Maar kijk rechts: de makers van XenonRecomp moesten precies de moeilijkheden van de vorige slide oplossen. Moeilijkheid twee, waar begint een functie? Ze lazen het uit een tabel in het bestand, de pdata-sectie, die Windows-achtige systemen gebruiken voor exceptions. Moeilijkheid vijf, indirect jumps: een switch wordt in machinecode een sprongtabel, en die herkennen ze aan een vast patroon van twee instructies. Virtuele functies, zoals in C++ of Java, lossen ze pas tijdens het draaien op. En de Xbox 360 is big-endian: bij elke geheugentoegang moeten de bytes omgedraaid worden.

Ook dit vroeg dus metadata. N64Recomp zegt het zelf in zijn README: de functie-informatie haal je het gemakkelijkst uit een bestaande disassembly of decompilatie. De trends bouwen op elkaar.""",
["Emulatie (tijdens het draaien) · static recompilation (vooraf naar C) · decompilatie (leesbaar, mensenwerk)",
 "addiu $r4 → ctx->r4 = ADD32(...): correct maar onleesbaar, een vertaling",
 "Zelda 64: Recompiled (05/2024), Sonic Unleashed Recompiled (03/2025); eigen game nodig",
 "XenonRecomp: function boundaries uit .pdata, jump tables via mtctr/bctr, big-endian",
 "Ook hier: metadata uit een bestaande disassembly of decomp",
 "→ Wat als de decompiler zich vergist?"],
    bron='github.com/N64Recomp/N64Recomp; github.com/hedge-dev/XenonRecomp (README)', case='Games'))

# ------------ deel 4: bytecode ------------
na('bytecode', slide('case-minecraft', 'Minecraft: bytecode, obfuscation en mappings',
    tijdlijn([('2009', 'Minecraft Java Edition: **obfuscated**, klassen heten `a`, `b`, `c`'),
              ('2010+', 'De community reconstrueert de namen zelf: **MCP**, later **Yarn** (Fabric)'),
              ('2019', 'Mojang publiceert zelf **mappings**, onder een beperkte licentie'),
              ('dec 2025', '**26.1-snapshot 1**: eerste build die **niet** meer obfuscated is')], size=28)
    + row(card('Waarom kon dat allemaal?', 'Java-bytecode staat op **niveau 1 à 2** van de ladder: structuur, types en strings blijven, enkel de namen waren weg.', size=31),
          groen('Waarom gaf Mojang toe?', 'Een modding-ecosysteem dat bij **elke update** opnieuw namen moest raden. Fabric stopt met Yarn: de namen van Mojang volstaan.', size=31),
          rood('Leesbaar is geen open source', 'De licentie blijft dezelfde. Lezen kan, **hergebruiken** mag niet zomaar.', size=31), gap=28, align='stretch'),
"""Bytecode verklapt bijna alles, zagen we. Minecraft is daar het grootste voorbeeld van, met een verhaal van vijftien jaar.

Minecraft Java Edition werd vanaf het begin geleverd met obfuscation: alle klassen, methodes en velden kregen namen als a, b en c. Dat is niveau twee van de ladder. De structuur, de types en de strings bleven staan, want de JVM heeft ze nodig.

Toch groeide er een enorme modding-community. Die deed het reverse-engineeringwerk zelf. Projecten als MCP en later Yarn van Fabric hielden een lijst bij: klasse a heet eigenlijk Block, methode b heet getHardness, enzovoort. Bij elke nieuwe versie van Minecraft veranderden de verzonnen namen, en moest de community de lijst opnieuw bijwerken. Een decompiler deed het vertaalwerk, mensen gaven de betekenis.

In 2019 gaf Mojang toe en publiceerde het zelf de mappings, de lijst van verzonnen naam naar echte naam. Wel onder een beperkte licentie: enkel als naslag. En in december 2025 ging het de laatste stap: de eerste snapshot van 26.1 is helemaal niet meer obfuscated. Fabric stopt met zijn eigen namenlijst, omdat die van Mojang nu gewoon in het spel staan.

Waarom deed Mojang dat? Omdat obfuscation hier niets tegenhield. Iedereen met een decompiler kon de code lezen. Het enige effect was dat elke mod-maker na elke update werk had. Kosten zonder baten: denk terug aan het threat model.

Eén belangrijke kanttekening. Leesbare code is geen open source. De licentie van Minecraft is niet veranderd. Je mag lezen hoe het werkt, maar je mag de code niet zomaar kopiëren. Dat verschil tussen lezen en hergebruiken komt in het deel over recht terug.""",
["Obfuscated sinds het begin: a, b, c (niveau 2)",
 "Community reconstrueerde namen: MCP, Yarn; bij elke update opnieuw",
 "2019: officiële mappings (beperkte licentie); dec 2025: 26.1-snapshot 1 zonder obfuscation",
 "Obfuscation hield niemand tegen, kostte enkel mod-makers werk",
 "Leesbaar ≠ open source: de licentie bleef",
 "→ C tegenover Rust"],
    bron='fabricmc.net/2025/10/31/obfuscation.html; minecraft.wiki, Java Edition 26.1-snapshot-1', case='Games'))

# ------------ deel 5: verdediging ------------
na('kb-dreiging', slide('case-denuvo', 'Twaalf weken: wat koopt Denuvo?',
    row(groot_getal('± 20%', 'minder **totale omzet** als Denuvo **meteen** gekraakt wordt', size=104),
        groot_getal('≈ 0', 'omzetverlies als Denuvo **12 weken** standhoudt', size=104),
        groot_getal('58 dagen', 'tot *007 First Light* Denuvo verwijderde: **263 MB** kleiner', size=104), gap=48)
    + ul(['**Volckmann** (*Entertainment Computing*, 2025): 86 Steam-games uit 2014–2022; omzet geschat via reviews en spelers. Conclusie: weinig reden voor Denuvo **na drie maanden**',
          'Denuvo = **VM-obfuscation** in het spel (niveau 6). Kost: *Resident Evil Village* haperde, de gekraakte versie niet (2021)',
          '2026: **hypervisor-bypasses** kraken nieuwe games op de dag van release (zie deel 6)',
          'Tegengeluid: een EU-studie (2017) vond geen robuust bewijs dat piraterij gameverkoop verdringt'], size=31)
    + p('Threat modeling met cijfers: de verdediger koopt **tijd**, en weet hoeveel die waard is.', 36, ROOD),
"""Het doel van bescherming is tijd winnen, zeiden we. Hoeveel is die tijd waard? Voor games bestaat daar een meting.

Denuvo is de bekendste anti-tamperbescherming voor pc-games. Het verpakt delen van het spel in virtuele-machinecode, niveau zes van onze ladder, en controleert of je een geldige licentie hebt. Het wordt toch gekraakt, soms na een maand, soms na een jaar, soms op dag één.

William Volckmann, een econoom, publiceerde in 2025 een studie over 86 Steam-games met Denuvo. Verkoopcijfers zijn geheim, dus hij schatte de omzet uit het aantal nieuwe reviews en spelers. Omdat het toeval is wanneer een game gekraakt wordt, kon hij vergelijken. Het resultaat: wordt Denuvo meteen gekraakt, dan verliest de game ongeveer twintig procent van zijn totale omzet. Houdt Denuvo twaalf weken stand, dan is het verlies bijna nul. Zijn conclusie: er is weinig reden om Denuvo langer dan drie maanden te gebruiken.

Uitgevers lijken dat te weten. 007 First Light verwijderde Denuvo in juli 2026, 58 dagen na de release. Het uitvoerbare bestand werd 263 megabyte kleiner. Dat is de omvang van de virtualisatie, en vergelijk het met de explosie van instructies bij VMProtect op de slide over de prijs.

Die prijs betaalt ook de eerlijke speler. Bij Resident Evil Village in 2021 haperde het spel tijdens gevechten, terwijl de gekraakte versie vlot liep. Capcom had een extra controlelaag in drukke code gezet.

En in 2026 werd het nog moeilijker: nieuwe technieken kraken games op de dag van release. Dat zien we in deel zes.

Twee kanttekeningen. De omzet is geschat, niet gemeten. En een studie in opdracht van de Europese Commissie vond in 2017 geen robuust bewijs dat piraterij de verkoop van games verdringt. Discussieer dus over de grootte van het effect, maar het principe blijft: bescherming koopt tijd, en die tijd heeft een prijs.""",
["Volckmann 2025: 86 games; meteen gekraakt ≈ −20% totale omzet; 12 weken standgehouden ≈ 0",
 "Omzet geschat via reviews en spelers (geen verkoopcijfers)",
 "007 First Light: Denuvo weg na 58 dagen, exe 263 MB kleiner",
 "Prijs voor eerlijke spelers: RE Village haperde, crack niet",
 "Tegengeluid: EU-studie 2017, geen robuust verdringingseffect",
 "→ De technieken"],
    bron='W. Volckmann II, Entertainment Computing 52 (2025), doi 10.1016/j.entcom.2024.100885; heise; Guru3D; Digital Foundry', case='Games'))

na('kb-praktijk', slide('case-client', 'Games die de client vertrouwden, en games die dat niet doen',
    row(rood('The Division (2016)', 'De client meldde zelf zijn positie en gezondheid. Cheaters **teleporteerden** en werden **onsterfelijk**. "The server never trusts what the client says."', size=31),
        rood('bnetd (2002)', 'Een nagebouwde Battle.net-server antwoordde **altijd "okay"** op elke CD-key. De client geloofde het.', size=31),
        groen('Valorant (2020): fog of war', 'De server stuurt **geen posities** van vijanden die je niet kan zien. Een wallhack heeft niets te lezen. Kost: eerst 50%, daarna **< 2%** van de serverframetijd.', size=31), gap=28, align='stretch')
    + spacer()
    + p('En als je de client niet kan controleren? **Apex Legends** sloot in oktober 2024 Linux en de Steam Deck uit: "no reliable way for us to differentiate a legitimate Steam Deck from a malicious cheat".', 32)
    + spacer()
    + p('Wat de client **weet**, weet de cheater. Wat de client **beslist**, beslist de cheater.', 42, ROOD),
"""Geen geheimen in de client en beslis op de server: in games zie je meteen wat er gebeurt als je dat niet doet.

The Division, 2016. De client vertelde de server zelf waar de speler stond en hoeveel gezondheid hij had, en de server geloofde het. Cheaters pasten die waarden in het geheugen aan, teleporteerden over de kaart en werden onsterfelijk. Netwerkprogrammeur Glenn Fiedler vatte het samen: in een goed ontworpen spel vertrouwt de server nooit wat de client zegt.

bnetd is het omgekeerde verhaal. Ontwikkelaars luisterden het netwerkverkeer van Blizzards Battle.net af en bouwden een eigen server na. Die server antwoordde altijd okay op elke CD-key, ook op een valse. En de game geloofde het, omdat de controle in het antwoord van de server zat dat de client blind vertrouwde. Blizzard spande een rechtszaak aan; die zien we in het deel over recht.

Valorant toont het goede voorbeeld. Een wallhack toont vijanden door muren. Dat kan enkel als de client weet waar die vijanden staan. Riot besliste: de server stuurt de positie van een vijand pas op het moment dat je hem bijna kan zien. Dat heet fog of war. Het kostte wel iets: het eerste prototype nam de helft van de rekentijd van de server in. Na optimalisatie was dat minder dan twee procent.

En als je de client niet kan vertrouwen en de beslissing niet naar de server kan verhuizen? Dan sluit je platformen uit. Apex Legends blokkeerde in 2024 Linux en de Steam Deck, omdat het geen manier zag om een echte Steam Deck te onderscheiden van een cheater.

De regel om te onthouden: wat de client weet, weet de cheater. Wat de client beslist, beslist de cheater. Dat geldt evengoed voor onze kortingscode als voor een shooter.""",
["The Division: client meldt positie/gezondheid → teleporteren, onsterfelijk",
 "bnetd: server zegt altijd 'okay' op een CD-key, client gelooft het",
 "Valorant fog of war: server stuurt enkel zichtbare vijanden; 50% → < 2% serverframetijd",
 "Apex 2024: Linux en Steam Deck uitgesloten (client niet te controleren)",
 "Wat de client weet/beslist, weet/beslist de cheater",
 "→ Deel 6: waarom is het zo moeilijk?"],
    bron='Game Developer (27/04/2016); Riot Games tech blog (14/04/2020); 8th Cir. Davidson v. Jung (2005); GamingOnLinux (31/10/2024)', case='Games'))

# ------------ deel 6: waarom moeilijk ------------
na('kb-mate', slide('case-ringen', 'De strijd om de laagste laag',
    tabel(['Laag', 'Verdediger', 'Aanvaller'],
          [['Ring 3: programma\'s', '**Denuvo**: VM-obfuscation in het spel', 'Cracks die het spel aanpassen'],
           ['Ring 0: kernel', '**Kernel-anti-cheat**: Vanguard start mee met Windows', 'Kwetsbare, maar ondertekende drivers'],
           ['Ring −1: hypervisor', 'Windows-beveiliging (VBS, HVCI)', '**Hypervisor-bypass** (2026): liegt Denuvo voor. Prijs: de gebruiker zet zijn beveiliging **uit**'],
           ['Hardware', 'IOMMU, DMA-bescherming', '**DMA-kaart** leest het geheugen; de cheat draait op een **tweede pc**']], [22, 38, 40], 29)
    + row(groen('De nieuwe richting: attestation', '**Vanguard On-Demand** (juni 2026): de **TPM** houdt bij welke drivers sinds het opstarten laadden. Niet altijd meekijken, maar achteraf laten **bewijzen**.', size=30),
          card('Na CrowdStrike', '8,5 miljoen crashende pc\'s (juli 2024). Microsoft laat antivirus sinds november 2026 **buiten de kernel** draaien.', size=30), gap=32, align='stretch'),
"""Het fundamentele probleem: de eigenaar bezit het toestel. In games zie je dat als een wapenwedloop over wie het laagst in het systeem zit. Wie lager zit, ziet alles wat erboven gebeurt, en kan erover liegen.

Ring drie is waar gewone programma's draaien. Daar zit Denuvo, in het spel zelf. Crackers passen het spel aan, zoals we zagen.

Ring nul is de kernel. Anti-cheatsoftware zoals Riot Vanguard draait daar, en startte zelfs mee met Windows. Waarom zo vroeg? Omdat een cheat anders een kwetsbare maar officieel ondertekende driver kan laden, zijn werk doen en verdwijnen voor de anti-cheat start.

Ring min één is de hypervisor, die onder het besturingssysteem zit. Eind 2025 verscheen een nieuwe aanpak om Denuvo te omzeilen: een eigen hypervisor die de processorinstructies onderschept waarmee Denuvo controleert, en valse antwoorden teruggeeft. Het spel zelf wordt niet aangepast. In 2026 werden zo games op de dag van release gekraakt. De prijs: de gebruiker moet de beveiliging van Windows zelf uitschakelen. Denuvo daagde in september 2026 een van de crackers voor de rechter.

En onder alles zit de hardware. Een DMA-kaart in een PCIe-slot leest het geheugen rechtstreeks, buiten de processor om. De cheatsoftware draait op een tweede computer, waar geen enkele anti-cheat bij kan. Riot ontdekte eind 2025 zelfs moederborden die zeiden dat hun bescherming aanstond, terwijl ze dat niet deed.

De verdediging zoekt daarom een andere weg. Vanguard On-Demand, juni 2026, laat de TPM-chip bijhouden welke drivers sinds het opstarten geladen werden. De anti-cheat hoeft niet meer altijd mee te kijken, maar vraagt achteraf een bewijs dat de hardware ondertekent. Dat heet attestation.

Rechts nog de achtergrond. Na de CrowdStrike-crash van juli 2024, met 8,5 miljoen pc's, wil Microsoft minder software in de kernel. Sinds november 2026 kan antivirus erbuiten draaien. Zo zie je dezelfde vraag op elke laag terugkomen: wie bezit het toestel?""",
["Wie lager zit, ziet alles erboven en kan erover liegen",
 "Ring 3 Denuvo · ring 0 kernel-anti-cheat (start mee: kwetsbare drivers) · ring −1 hypervisor-bypass · hardware: DMA + tweede pc",
 "Hypervisor-bypass: gebruiker zet VBS/HVCI zelf uit; Denuvo klaagt voices38 aan (09/2026)",
 "Attestation: TPM bewijst achteraf welke drivers laadden (Vanguard On-Demand, 06/2026)",
 "CrowdStrike 2024 → antivirus buiten de kernel (11/2026)",
 "→ Wat zegt de wiskunde?"],
    bron="Tom's Hardware (04/2026); TorrentFreak (03 en 09/2026); Riot Games (12/2025, 06/2026); Windows blog (11/2026)", case='Games'))

na('prijs', slide('case-consoles', 'Zelfs met eigen hardware: consoles',
    row(rood('PS3 (2010): één getal', 'Sony ondertekende software met **ECDSA**, maar gebruikte telkens **hetzelfde** "willekeurige" getal. Twee handtekeningen volstonden om de **private key** uit te rekenen.', size=31),
        rood('Switch (2018): onherstelbaar', 'In de **bootROM** van de Tegra X1 kopieert een USB-verzoek tot **65.535 bytes** in een kleine buffer. ROM is ROM: enkel **nieuwe hardware** loste het op.', size=31),
        rood('Switch 2 (oktober 2026)', 'Jailbreak via een **oud Switch 1-spel** (SmileBASIC 4), volgens Nintendo Life gebouwd **met hulp van OpenAI Codex**. Nintendo haalde het spel uit de winkel.', size=31), gap=28, align='stretch')
    + spacer()
    + row(card('Kerckhoffs in de praktijk', 'De cryptografie van Sony was in orde. De **implementatie** niet.', size=33),
          card('De asymmetrie in de praktijk', 'Wat in ROM staat, moet **vóór de release** juist zijn. De aanvaller heeft jaren.', size=33), gap=32, align='stretch')
    + spacer(),
"""Consoles zijn het sterkste geval voor de verdediger. De fabrikant ontwerpt de hardware, de chips, de firmware en het besturingssysteem zelf. En toch.

PlayStation 3, eind 2010. Sony ondertekende alle software met ECDSA, een degelijk algoritme. Maar ECDSA vraagt bij elke handtekening een nieuw willekeurig getal. Sony gebruikte telkens hetzelfde. Met twee handtekeningen heb je dan twee vergelijkingen met twee onbekenden, en kan je de private key gewoon uitrekenen. De groep fail0verflow toonde dat op een hackercongres. Kerckhoffs, van de vorige slide: de cryptografie was goed, de implementatie niet.

Nintendo Switch, 2018. De Tegra X1-chip heeft een bootROM: de allereerste code die start, gebakken in de chip zelf. In de USB-herstelmodus vroeg die code niet na hoeveel bytes ze moest kopiëren. Vraag je er tot 65.535, dan overschrijf je de stack. Dat is exact het soort out-of-bounds-fout waar Rust je tegen beschermt. En omdat het ROM is, kon geen enkele update het oplossen. Enkel nieuwe hardware.

Switch 2, oktober 2026. De eerste jailbreak gebruikte een oud Switch 1-programmeerspel, SmileBASIC 4, dat in compatibiliteitsmodus draait. Volgens Nintendo Life bouwde de maker het met hulp van OpenAI Codex. Nintendo haalde het spel uit de winkel en blokkeerde de truc in een update.

Wat neem je mee? Dit is de asymmetrie van daarnet. De verdediger moet het vóór de release goed doen, zeker in hardware. De aanvaller heeft jaren tijd, en tegenwoordig ook een AI-agent.""",
["PS3: ECDSA met telkens hetzelfde getal → private key berekenbaar (fail0verflow, 2010)",
 "Switch: bootROM kopieert tot 65.535 bytes zonder controle → stack overschreven; enkel nieuwe hardware",
 "Switch 2 (10/2026): jailbreak via oud spel, met hulp van Codex",
 "Kerckhoffs: crypto goed, implementatie niet; asymmetrie: ROM moet vóór release kloppen",
 "→ Praktijk: GTA VI op pc?"],
    bron='27C3, "Console Hacking 2010"; ReSwitched, Fusée Gelée (23/04/2018); Nintendo Life (11/2026)', case='Games'))

# ------------ praktijk: Adobe ------------
na('kb-decompiler', divider('div-adobe', 'Praktijk', 'Adobe: software die blijft leven', 'Hoe herbouw je een programma dat zijn maker heeft opgegeven?',
"""Voor we bij REA komen, een praktijkdeel. We kijken naar software van Adobe, en vooral naar wat er gebeurt als een fabrikant ermee stopt.

Waarom is dat belangrijk? Een studie van de Video Game History Foundation uit 2023 vond dat 87 procent van de klassieke games die in de Verenigde Staten verschenen, niet meer te koop is. Flashpoint, een archief van Flash-games, bewaart er meer dan tweehonderdduizend. En het Europese burgerinitiatief Stop Destroying Videogames haalde in 2025 bijna 1,3 miljoen geldige handtekeningen. De Europese Commissie antwoordde in juni 2026 dat ze geen wettelijke plicht kan opleggen om games speelbaar te houden.

Als de wet het niet regelt, blijft er één weg over: reverse engineering. We bekijken Flash, Shockwave, Photoshop op Linux en de bestandsformaten van Adobe.""",
["87% van klassieke games niet meer te koop (VGHF, 2023); Flashpoint > 200.000 items",
 "Stop Destroying Videogames: ± 1,3 miljoen handtekeningen; Commissie (06/2026): geen wettelijke plicht",
 "Dan blijft reverse engineering de enige weg",
 "→ Flash"]))

na('div-adobe', slide('case-flash', 'Flash: van lekkenparadijs naar Rust',
    tijdlijn([('2015', '**Hacking Team**-lek: drie Flash-zerodays (*use-after-free*)'),
              ('31/12/2020', 'Adobe stopt met Flash Player'),
              ('12/01/2021', 'Flash Player **blokkeert zichzelf**: de *time bomb*'),
              ('mei 2026', 'Eerste stabiele release van **Ruffle**'),
              ('nov 2026', '**itch.io** speelt 2.581 Flash-games met Ruffle')], size=26)
    + row(groot_getal('25% → 82%', 'van de **AS3-API** nagebouwd (2023 → nov. 2026)', size=88),
          groot_getal('4.500+', '**conformance tests** tegen de echte Flash Player', size=88),
          groot_getal('1 miljoen+', 'actieve gebruikers van de Chrome-extensie', size=88), gap=40)
    + p('**Ruffle**: Flash Player herschreven in **Rust**, gecompileerd naar **WebAssembly**. Gebruikt door het Internet Archive, Newgrounds, Armor Games en Coolmath Games.', 32),
"""Flash was jarenlang overal: games, animaties, hele websites. Het was ook het grootste beveiligingsprobleem van het web. Toen in 2015 de gegevens van Hacking Team lekten, een Italiaans bedrijf dat spionagesoftware verkocht, zaten er drie onbekende lekken in Flash bij. Alle drie use-after-free: geheugen gebruiken nadat het vrijgegeven is. Binnen enkele dagen gebruikten criminelen ze. Herinner je het borrowing-voorbeeld: precies dat soort fout weigert de Rust-compiler.

Adobe stopte eind 2020 met Flash. Op 12 januari 2021 weigerde Flash Player zelf om nog inhoud af te spelen: een ingebouwde tijdbom. Volgens Chinese berichten viel die dag zelfs een dispatchsysteem van een treinstation in Dalian uit, tot iemand een oudere versie installeerde.

Wat met tienduizenden games en animaties? Daar komt Ruffle. Een Flash Player, volledig opnieuw geschreven in Rust, en gecompileerd naar WebAssembly zodat hij in elke browser draait. Twee onderwerpen uit eerdere lessen in één project. Het Internet Archive, Newgrounds, Armor Games en Coolmath Games gebruiken het. In mei 2026 kwam de eerste stabiele versie, en in november zette itch.io meer dan 2.500 Flash-games weer online met Ruffle, zonder dat de makers iets moesten aanpassen.

Kijk naar de cijfers. Van de API van ActionScript 3, de taal van latere Flash-games, was begin 2023 een kwart nagebouwd, nu 82 procent. Er zijn meer dan 4.500 tests die het gedrag vergelijken met de echte Flash Player. En de Chrome-extensie heeft meer dan een miljoen gebruikers.

De ironie: Flash was onveilig omdat het een grote C++-codebasis was die onbetrouwbare bestanden van het internet uitvoerde. Ruffle doet hetzelfde, maar in een geheugenveilige taal en in de sandbox van WebAssembly. Hoe bouw je zoiets na? Dat is de volgende slide.""",
["2015 Hacking Team: drie Flash-zerodays, allemaal use-after-free (zie borrowing)",
 "31/12/2020 einde; 12/01/2021 time bomb (o.a. treinstation Dalian, volgens Chinese berichten)",
 "Ruffle: Rust → WebAssembly; Internet Archive, Newgrounds, Armor Games, Coolmath",
 "Stabiel sinds 05/2026; itch.io 11/2026: 2.581 games",
 "AS3-API 25% → 82%; 4.500+ conformance tests; 1 miljoen+ gebruikers",
 "→ Hoe bouw je dat na?"],
    bron='adobe.com (Flash Player EOL); ruffle.rs/blog (04/11/2026); itch.io (11/2026); Zscaler (07/2015)', case='Adobe'))

na('case-flash', slide('case-ruffle', 'Hoe bouw je Flash na zonder Flash te decompileren?',
    row(col(h3('Eén test in Ruffle', 36),
            code('''
tests/swfs/avm2/een_test/
  test.swf     # klein Flash-programma dat trace() gebruikt
  output.txt   # uitvoer van de echte Flash Player
  test.toml    # opties, bv. kleine afwijking toegestaan''', 'bash', 25),
            ul(['Ruffle moet **exact dezelfde uitvoer** geven',
                'Ook de rare kantjes: een `URLRequest` met een lege body wordt een **GET**; `ByteArray.compress` moet **dezelfde bytes** geven',
                'Fout nagebouwd? Een **zwart scherm** in *Typing Maniac*, te dikke lijnen in *Club Penguin*'], size=30), flex='1.25'),
        col(rood('De regel van het project', '"It is strictly forbidden to decompile Flash Player, Flash Professional, Adobe Animate…" Enkel de **uitvoer** bekijken.', size=30),
            groen('Juridisch: art. 5(3)', 'Observeren, bestuderen en testen tijdens normaal gebruik **mag**, en een contract kan het niet verbieden.', size=30),
            card('De prijs van gratis', '± $179.000 aan giften **in totaal**, ± 19.000 sterren, en maintainers met een burn-out.', size=30)), gap=44),
"""Hoe bouw je een programma na dat zo groot en ongedocumenteerd is? Adobe publiceerde wel een specificatie van het bestandsformaat SWF. Maar wat de speler precies doet met elke instructie, met elke rare combinatie, staat nergens.

Ruffle kiest een strikte methode, en die is heel leerrijk. Links de structuur van één test. test.swf is een klein Flash-programma dat met trace tekst wegschrijft, zoals console.log. output.txt is wat de echte Flash Player, de debugversie van Adobe, daarvan maakte. Ruffle moet exact dezelfde tekst produceren. In het optiebestand kan je bijvoorbeeld een kleine afwijking toestaan bij kommagetallen, omdat Rust en Flash soms anders afronden. Meer dan 4.500 zulke tests draaien bij elke wijziging.

Zo vinden ze de rare kantjes. Een netwerkverzoek met een lege body stuurt Flash als GET in plaats van POST. Compressie moet exact dezelfde bytes geven als bij Flash, want sommige games controleren dat. En als je één detail mist, merk je het in echte games: Typing Maniac toonde een zwart scherm, Club Penguin tekende veel te dikke lijnen.

Rechts de belangrijkste regel uit hun handleiding voor bijdragers: het is strikt verboden om Flash Player of Adobe Animate te decompileren. Ze kijken enkel naar de uitvoer. Dat is black-box reverse engineering, dynamische analyse in zijn zuiverste vorm. Het is ook een vorm van clean room: niemand heeft de code van Adobe gezien.

Juridisch zit dat stevig. Herinner je artikel 5, lid 3 van de Softwarerichtlijn: observeren, bestuderen en testen tijdens normaal gebruik mag, en geen contract kan dat verbieden. Decompileren zou het pas lastig maken.

En dan de keerzijde. Een project met een miljoen gebruikers kreeg in totaal ongeveer 179.000 dollar aan giften. De makers schrijven zelf over burn-out. Denk eraan wanneer je de volgende keer een gratis tool gebruikt.""",
["Test = test.swf + output.txt van de echte Flash Player; Ruffle moet exact hetzelfde geven",
 "Rare kantjes: lege body → GET; compress moet dezelfde bytes geven",
 "Gemist detail → zwart scherm (Typing Maniac), dikke lijnen (Club Penguin)",
 "Regel: Flash decompileren verboden; enkel uitvoer bekijken = black-box, clean room",
 "Juridisch: art. 5(3) observeren en testen mag, contract kan het niet verbieden",
 "± $179.000 giften voor 1 miljoen gebruikers; burn-out",
 "→ Shockwave"],
    bron='github.com/ruffle-rs/ruffle (CONTRIBUTING.md, tests/README.md); ruffle.rs/blog; opencollective.com/ruffle', case='Adobe'))

na('case-ruffle', slide('case-shockwave', 'Shockwave: Lingo-bytecode terug naar broncode',
    tabel(['Project', 'Wat doet het?'],
          [['ProjectorRays', 'Maakt van een **beschermde** Director-film (`.dcr`) weer een bewerkbare (`.dir`), en zet de **Lingo-bytecode** terug om in broncode'],
           ['dirplayer-rs (2026)', 'Een volledige Director-speler in **Rust**, gecompileerd naar **WebAssembly**. *Habbo Hotel* en *LEGO Junkbot* speelbaar'],
           ['ScummVM', 'Herkent **1.595** Director-titels (december 2023) en speelt er steeds meer af']], [26, 74], 30)
    + row(card('De lange staart', 'Elke **native plug-in** (Xtra) moet apart nagebouwd worden: 63 bij ScummVM. *Habbo* werkte pas met een eigen netwerk-Xtra.', size=30),
          rood('Waarom Rust?', '"Parsing decades-old, untrusted binary blobs and undocumented bytecode is a **memory safety nightmare**."', size=30),
          groen('Bytecode, weer', 'Net als bij Java en Flash bewaart Lingo-bytecode namen en structuur. Daarom lukt decompileren tot **leesbare** broncode.', size=30), gap=28, align='stretch'),
"""Flash had een oudere broer: Shockwave, gemaakt met Macromedia Director. Veel cd-roms en webgames uit de jaren negentig en het begin van de jaren tweeduizend draaiden erop, en Habbo Hotel is het bekendste voorbeeld. Adobe stopte er in 2019 mee.

Drie projecten houden het in leven. ProjectorRays doet iets dat we in deze les nog niet zagen: het maakt van een gepubliceerde, beschermde film opnieuw een bewerkbaar project. Daarvoor zet het de Lingo-bytecode, de scripttaal van Director, terug om in broncode. Voor veel oude projecten is dat de enige kopie van de broncode die nog bestaat: de makers zijn hun originelen al lang kwijt.

dirplayer-rs werd in maart 2026 voorgesteld door een groep vrienden die er twee jaar aan werkten, in hun eigen woorden iets waanzinnigs: de hele Director-engine van nul herbouwen. Opnieuw Rust en WebAssembly. Habbo Hotel en LEGO Junkbot zijn speelbaar in de browser.

ScummVM, bekend van oude avonturengames, herkent ondertussen bijna zestienhonderd Director-titels.

Linksonder het probleem van de lange staart. Director-films gebruiken native plug-ins, Xtras genaamd, gewone machinecode. Die moet je elk apart reverse engineeren en nabouwen. Habbo werkte pas toen het team de netwerk-Xtra nagebouwd had.

In het midden het citaat van het project over waarom Rust: decennia oude, onbetrouwbare binaire bestanden en ongedocumenteerde bytecode parsen is een nachtmerrie voor geheugenveiligheid. Dezelfde reden als bij Ruffle.

En rechts het verband met deel vier: Lingo is bytecode, net als Java en ActionScript, met namen en structuur. Daarom lukt het decompileren hier tot echt leesbare code, en bij een Rust-binary niet.""",
["Shockwave/Director: cd-roms en webgames, Habbo Hotel; Adobe stopte in 2019",
 "ProjectorRays: beschermde .dcr → bewerkbare .dir, Lingo-bytecode → broncode (vaak enige kopie)",
 "dirplayer-rs (03/2026): Rust + Wasm, Habbo en LEGO Junkbot speelbaar",
 "Lange staart: elke native Xtra apart nabouwen",
 "Rust omdat oude onbetrouwbare blobs parsen een geheugenrisico is",
 "Lingo = bytecode met namen → leesbaar te decompileren (niveau 1)",
 "→ Photoshop op Linux"],
    bron='github.com/ProjectorRays/ProjectorRays; github.com/igorlira/dirplayer-rs; scummvm.org (14/12/2023)', case='Adobe'))

na('case-shockwave', slide('case-photoshop', 'Photoshop op Linux, zonder Windows te decompileren',
    flow(card('Creative Cloud-installer', 'een app in **HTML en JavaScript**', size=31),
         card('MSHTML en MSXML', 'de Internet Explorer-engine en XML-parser van Windows', size=31),
         rood('Wine', 'bouwt die onderdelen van Windows na, met **kleine verschillen**', size=31))
    + ul(['Januari 2026: patches van ontwikkelaar *PhialsBasement*, getest met de installers van Photoshop 2021 en 2025',
          'JavaScript-events in IE9-modus werden als **tekst** bewaard in plaats van **uitgevoerd**',
          'Windows **aanvaardt** een XML-declaratie midden in een element; libxml2 weigert ze'], size=31)
    + row(rood('De regel van Wine', 'Geen Windows-code disassembleren, geen gelekte broncode. Enkel **testprogramma\'s** die het gedrag op echt Windows meten.', size=30),
          groen('De reviewer', '"If tests pass on Windows reliably, it means the behavior is correct." Februari 2026: **deels** in Wine opgenomen, de rest in aparte builds.', size=30), gap=32, align='stretch'),
"""Een heel ander soort Adobe-case: Photoshop werkt niet op Linux, en Adobe maakt geen Linux-versie. Wine kan Windows-programma's op Linux draaien door de onderdelen van Windows na te bouwen. Maar de installer van Creative Cloud weigerde al jaren.

Waarom? Kijk naar de bovenste rij. Die installer is eigenlijk een webapp in HTML en JavaScript. Hij draait in MSHTML, de oude Internet Explorer-engine die in Windows zit, en gebruikt MSXML om XML te lezen. Wine bouwt die na, maar met kleine verschillen.

In januari 2026 stuurde een ontwikkelaar die zich PhialsBasement noemt een reeks patches in. Twee voorbeelden. Event-handlers in JavaScript werden in Wine als gewone tekst bewaard in plaats van als code uitgevoerd, waardoor knoppen niets deden. En Windows aanvaardt een XML-declaratie midden in een element, wat volgens de standaard niet mag. De open-source parser libxml2 weigert dat terecht. De installer rekende op het foute gedrag van Windows. Dat is typisch: je moet niet de specificatie nabouwen, maar wat het origineel werkelijk doet, inclusief zijn fouten.

Linksonder de regel van Wine, al dertig jaar. Wie bijdraagt, mag geen Windows-code disassembleren en geen gelekte broncode bekijken. Je schrijft een testprogramma, draait het op echt Windows, en kijkt wat er gebeurt. Dat is dezelfde methode als Ruffle. Het origineel is de specificatie.

Rechts wat er gebeurde. Een reviewer van Wine weigerde een deel van de patches en vroeg om tests die op echt Windows slagen. Zijn redenering: als de test betrouwbaar slaagt op Windows, dan is het gedrag juist. Hij schreef er zelf een, en die fix werd in februari 2026 opgenomen. Andere delen niet: die zitten enkel in aparte, aangepaste builds.

Twee lessen. Interoperabiliteit is precies waarvoor de Softwarerichtlijn reverse engineering toestaat. En een open-sourceproject aanvaardt niet zomaar code die werkt: het wil bewijs dat ze juist is. Herken je dat? Het is het idee achter de Evidence van REA.""",
["Installer = HTML/JS-app in MSHTML (IE-engine) + MSXML",
 "Patches 01/2026: events als tekst i.p.v. code; Windows aanvaardt foute XML, libxml2 niet",
 "Nabouwen wat het origineel doet, inclusief zijn fouten",
 "Wine-regel: niet disassembleren, enkel testprogramma's op echt Windows (zoals Ruffle)",
 "Reviewer: 'tests pass on Windows → behavior correct'; deels opgenomen (02/2026)",
 "Interoperabiliteit + bewijs vragen (vergelijk Evidence)",
 "→ Formaten"],
    bron='github.com/ValveSoftware/wine/pull/310; gitlab.winehq.org/wine/wine MR 10004; Wine Clean Room Guidelines', case='Adobe'))

na('case-photoshop', slide('case-formaten', 'Jouw bestanden, hun formaat: PSD, XD en Animate',
    row(card('PSD: een spec met gaten', 'Adobe publiceert een specificatie, met stukken als "not documented". Krita: "it needs to be reverse engineered". **Photopea**, één ontwikkelaar sinds 2013, opent PSD, XD, Sketch en Figma in de browser.', size=31),
        card('XD: "error 86"', 'XD wordt niet meer ontwikkeld (2023). Een `.xd` is een **ZIP met JSON**. Met `unzip -Zv` vond een vertaler het verschil: `mimetype` moet het **eerste** bestand zijn, **niet gecomprimeerd**.', size=31),
        card('Animate: twee dagen', '**2 februari 2026**: Adobe kondigt het einde aan. **4 februari**: teruggedraaid na protest, "maintenance mode". Wat met al die `.fla`-bestanden?', size=31), gap=28, align='stretch')
    + spacer()
    + p('Een gesloten formaat is een **afhankelijkheid**. Het formaat reverse engineeren is vaak de enige uitweg, en het doel heet **interoperabiliteit**.', 38, ROOD)
    + spacer(),
"""De laatste Adobe-case gaat over iets dat jullie allemaal hebben: bestanden. Wie bepaalt of je ze binnen tien jaar nog kan openen?

Links PSD, het formaat van Photoshop. Adobe publiceert een specificatie, maar daar staan stukken in met de vermelding: niet gedocumenteerd. De handleiding van Krita zegt het eerlijk: PSD moet je reverse engineeren, en geen enkel ander programma zal het ooit voor honderd procent ondersteunen. Toch bouwde één ontwikkelaar, Ivan Kutskir, vanaf 2013 Photopea: een beeldbewerker in de browser die PSD opent, en ook XD, Sketch en Figma. Het begon als experiment: kan ik een PSD-bestand parsen in de browser?

In het midden XD, Adobes ontwerptool, die sinds 2023 niet meer verder ontwikkeld wordt. Een vertaler wilde XD-bestanden automatisch aanpassen, maar na elke wijziging gaf XD foutcode 86. Hij ontdekte dat een xd-bestand gewoon een ZIP is met JSON erin. Met unzip -Zv vergeleek hij de inhoudstafel van een werkend en een kapot bestand. Het verschil: het bestandje mimetype moet als eerste in het archief staan, en mag niet gecomprimeerd zijn. Dat is reverse engineering met één commando: twee versies naast elkaar leggen, en kijken wat verschilt. Hetzelfde idee als patch diffing.

Rechts Animate, de opvolger van Flash Professional. Op 2 februari 2026 kondigde Adobe aan dat het ermee stopte. Twee dagen later draaide het dat terug na protest van de gebruikers: geen nieuwe functies, maar ook geen einddatum. Voor animatiestudio's met jaren werk in fla-bestanden was dat een schok: hun eigen werk hangt af van één programma van één bedrijf.

De conclusie: een gesloten formaat is een afhankelijkheid, net als een bibliotheek in je supply chain. Het formaat reverse engineeren is vaak de enige uitweg. En het doel daarvan heeft in het recht een naam: interoperabiliteit.""",
["PSD: spec met 'not documented'; Krita: moet je reverse engineeren; Photopea (1 ontwikkelaar, 2013)",
 "XD: ZIP met JSON; unzip -Zv werkend vs kapot → mimetype eerst en ongecomprimeerd (diffing)",
 "Animate: einde aangekondigd 02/02/2026, teruggedraaid 04/02/2026",
 "Gesloten formaat = afhankelijkheid; doel = interoperabiliteit",
 "→ Trend 1: REA"],
    bron='Adobe Photoshop File Formats Specification; docs.krita.org; gergelyv.substack.com (12/2024); TechRadar (02/2026)', case='Adobe'))

# ------------ trend 2: AI ------------
na('kb-ai-grenzen', slide('case-snowboard', 'Een Nintendo 64-game decompileren met AI-agents',
    row(groot_getal('596 dagen', '*Snowboard Kids 2* tot 100% (2.995 functies), deels met AI', size=96),
        groot_getal('84 dagen', '*Snowboard Kids* tot 100% (2.145 functies), met agents', size=96),
        groot_getal('4,8%', 'van de matches had nog **een mens** nodig', size=96), gap=48)
    + flow(card('Scorer', 'kiest de volgende functie op **moeilijkheid**', size=30),
           card('Agent', '± 10 pogingen per functie; **4 tegelijk**, elk in een eigen git worktree', size=30),
           card('Compiler', 'bouwt en vergelijkt **byte per byte**', size=30),
           groen('Commit', 'of: op de lijst "moeilijk"', size=30))
    + row(groen('Waarom werkt het hier zo goed?', 'De compiler is een **automatisch orakel**: een poging is juist of fout. Vergelijk met "begrijpen lukt vaker dan correct doen".', size=30),
          rood('Matching is geen begrijpen', 'Zonder AI matchte m2c **17 van 1.830** functies (0,93%). Mét AI blijven veel namen gegenereerd en de assets binaire blobs.', size=30), gap=32, align='stretch'),
"""We zagen dat AI-agents vaak iets begrijpen, maar het minder vaak correct uitvoeren. Er is één taak waar ze uitzonderlijk goed scoren, en de reden is leerrijk.

Chris Lewis decompileert Nintendo 64-games met matching decompilation, zoals Mario 64. Hij begon in september 2024 aan Snowboard Kids 2. In november 2025 schreef hij een blogpost over een eenvoudige lus. Een scorer kiest de volgende functie, eerst de gemakkelijkste. Claude Code krijgt die functie en ongeveer tien pogingen. Na elke poging compileert de originele compiler de code en vergelijkt het resultaat byte per byte. Klopt het, dan volgt een commit. Lukt het niet, dan komt de functie op een lijst voor mensen. In drie weken ging het sneller dan in de drie maanden ervoor. In mei 2026 was de game voor honderd procent gedecompileerd: 596 dagen, bijna drieduizend functies. De laatste tien moeilijkste functies loste de community op.

Daarna deed hij het eerste Snowboard Kids, met vier agents tegelijk, elk in een eigen git worktree. Resultaat: honderd procent in 84 dagen. Slechts 4,8 procent van de geslaagde matches had nog hulp van een expert nodig.

Waarom werkt het hier zo goed, terwijl agents elders zo vaak falen? Kijk naar de groene kaart. De compiler is een automatisch orakel. Een poging is juist of fout, en de machine kan dat zelf controleren. Een agent die hallucineert, wordt meteen betrapt. Dat is het ideaal waar verify_reconstruction van REA naar streeft, maar dan perfect.

Maar kijk ook naar de rode kaart. Zonder AI matchte m2c, het klassieke hulpmiddel, minder dan één procent van de functies. Met AI is de code wel byte-identiek, maar veel namen zijn nog gegenereerd en de afbeeldingen en geluiden zijn nog onbewerkte data. Matching is niet hetzelfde als begrijpen. Een mens moet de betekenis nog geven.""",
["Lus: scorer kiest functie → agent (± 10 pogingen) → compiler vergelijkt byte per byte → commit",
 "Snowboard Kids 2: 596 dagen tot 100% (2.995 functies), laatste tien door mensen",
 "Snowboard Kids: 84 dagen, 4 agents parallel, 4,8% met expert",
 "Werkt omdat de compiler een automatisch orakel is: hallucinatie wordt meteen betrapt",
 "m2c zonder AI: 0,93%; met AI: byte-identiek maar namen gegenereerd → matching ≠ begrijpen",
 "→ De keerzijde"],
    bron='blog.chrislewis.au (27/11/2025, 17/05/2026, 26/08/2026); github.com/cdlewis/snowboardkids2-decomp', case='Games'))

na('case-snowboard', slide('case-decompdev', 'De keerzijde: van wie is een decompilatie?',
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px 32px">'
    + rood('decomp.dev stopt (oktober 2026)', 'Het scorebord van decomp-projecten gaat offline: "now causing more harm than good". Forks die **andermans project** met AI afwerken, haastige ports.', size=31)
    + rood('Een AI-fork van Pokémon', 'Een fork van *pokeheartgold* claimt een byte-identieke build, gemaakt met agents. Het originele team wil er volgens de fork niet mee geassocieerd worden.', size=31)
    + card('"No AI Stance"', '*Unleashed Recompiled* weigert elke bijdrage die met generatieve AI gemaakt is.', size=31)
    + card('De aanvaller ook', 'De eerste Switch 2-jailbreak (oktober 2026) werd gebouwd met hulp van een codeeragent.', size=31)
    + '</div>' + spacer()
    + p('Discussie: als een agent het werk van een team in **weken** afmaakt, van wie is het resultaat? En wie draagt het **juridische risico** van een project dat Nintendo-code reconstrueert?', 36),
"""Het verhaal van Snowboard Kids is indrukwekkend, maar het heeft een keerzijde, en die maakt de community in 2026 los.

decomp.dev was het scorebord van de decomp-community: per project zag je hoeveel procent al gematcht was. In oktober 2026 zette de maker het af. Zijn uitleg: het scorebord doet meer kwaad dan goed. Mensen namen het werk van een team dat jaren bezig was, lieten er agents op los en brachten een afgewerkte fork uit. Er verschenen haastige ports van lage kwaliteit. Hij zegt uitdrukkelijk dat hij niet tegen AI is, wel tegen wat er met het gemeenschapsgevoel gebeurde.

Een concreet voorbeeld: een fork van pokeheartgold, de decompilatie van Pokémon HeartGold, claimt een byte-identieke build die met agents gemaakt werd. Volgens de README van die fork aanvaardt het originele team geen AI-code en wil het niet met de fork geassocieerd worden.

Sommige projecten kiezen een harde lijn. Unleashed Recompiled, dat we bij static recompilation zagen, weigert elke bijdrage die met generatieve AI gemaakt is.

En de aanvaller wordt evengoed goedkoper: de eerste jailbreak van de Switch 2 werd volgens de pers gebouwd met hulp van een codeeragent.

Tijd voor discussie. Als een agent het werk van een team in enkele weken afmaakt, van wie is het resultaat dan? Van het team dat de structuur bouwde, of van wie de agent startte? En denk aan het juridische risico. Een decompilatie reconstrueert code die auteursrechtelijk beschermd is. Hoe meer projecten afgewerkt worden, hoe interessanter ze worden voor de advocaten van Nintendo. Wie draagt dat risico?""",
["decomp.dev offline (10/2026): 'more harm than good'; AI-forks van andermans project, haastige ports",
 "pokeheartgold-fork met agents; origineel team distantieert zich (volgens de fork)",
 "Unleashed Recompiled: geen AI-bijdragen",
 "Switch 2-jailbreak met codeeragent: aanvaller ook goedkoper",
 "Discussie: van wie is het resultaat, wie draagt het juridische risico?",
 "→ Wat verandert er als het goedkoop wordt?"],
    bron='decomp.dev; XDA Developers (10/2026); github.com/hedge-dev/UnleashedRecomp (README)', case='Games'))

# ------------ recht ------------
na('kb-recht', slide('case-recht-vs', 'Dezelfde daad, ander recht: de VS tegenover de EU',
    tabel(['Zaak (VS)', 'Wat gebeurde er?', 'Uitkomst'],
          [['Sega v. Accolade (1992)', 'Genesis-games **gedisassembleerd** om de lockout te begrijpen', '**Fair use**: de enige weg naar de functionele elementen'],
           ['Sony v. Connectix (2000)', 'PlayStation-BIOS gedisassembleerd voor een **emulator** op de Mac', '**Fair use**. Sony kocht het product daarna op en stopte het'],
           ['Blizzard v. bnetd (2005)', 'Battle.net **afgeluisterd** en de server nagebouwd', '**Verloren**: de EULA verbood reverse engineering, plus de DMCA']], [26, 40, 34], 29)
    + row(rood('VS, Court of Appeals (2005)', '"Appellants contractually accepted restrictions on their ability to reverse engineer."', size=31),
          groen('EU, art. 8 Richtlijn 2009/24/EG', 'Contractbepalingen die ingaan tegen art. 6 of art. 5(2) en 5(3) zijn **nietig**.', size=31), gap=32, align='stretch')
    + p('In de EU kan een licentie observeren, testen en decompileren voor interoperabiliteit **niet** verbieden. In de VS wel.', 34, ROOD),
"""Het Europese recht kennen we nu. Ter vergelijking drie bekende Amerikaanse zaken, alle drie over games.

Sega tegen Accolade, 1992. Accolade wilde games maken voor de Sega Genesis zonder licentie. Het disassembleerde drie Sega-games om te achterhalen hoe de console controleert of een cartridge officieel is. Het hof oordeelde: disassembleren is fair use, als dat de enige manier is om de functionele elementen te begrijpen en je een legitieme reden hebt.

Sony tegen Connectix, 2000. Connectix bouwde een PlayStation-emulator voor de Mac en disassembleerde daarvoor herhaaldelijk de BIOS van de PlayStation. Ook dat was fair use. Sony kocht het product daarna op en stopte het. Wat het hof niet verbood, loste geld op.

Blizzard tegen bnetd, 2005. De makers luisterden het netwerkverkeer van Battle.net af en bouwden een eigen server, die we daarnet zagen. Zij verloren. Waarom? Ze hadden bij de installatie een licentie aanvaard die reverse engineering verbood. Het hof: ze hebben contractueel aanvaard dat ze niet mochten reverse engineeren. En het omzeilen van de CD-key-controle viel onder de DMCA.

Nu het contrast. In Europa zegt artikel 8 van de Softwarerichtlijn dat zulke contractbepalingen nietig zijn als ze ingaan tegen artikel 6, decompileren voor interoperabiliteit, of tegen artikel 5, lid 2 en 3, observeren en testen. De clausule in de licentie van Blizzard had hier dus geen kracht gehad. Of bnetd aan de strikte voorwaarden van artikel 6 voldeed, is een andere vraag, en het omzeilen van een beveiliging is in Europa ook apart geregeld.

Onthoud: dezelfde daad kan in de VS verboden zijn en in de EU toegelaten, en omgekeerd. Kijk altijd welk recht van toepassing is.""",
["Sega v. Accolade 1992: disassembleren voor compatibiliteit = fair use",
 "Sony v. Connectix 2000: BIOS disassembleren voor emulator = fair use (Sony kocht het op)",
 "Blizzard v. bnetd 2005: verloren door EULA-verbod + DMCA",
 "EU art. 8: contract tegen art. 6 of 5(2)–(3) is nietig",
 "Zelfde daad, ander recht: kijk welk recht geldt",
 "→ Reverse engineering voor de rechter"],
    bron='977 F.2d 1510 (9th Cir. 1992); 203 F.3d 596 (9th Cir. 2000); 422 F.3d 630 (8th Cir. 2005); Richtlijn 2009/24/EG', case='Recht'))

na('case-recht-vs', slide('case-rechtszaken', 'Reverse engineering voor de rechter',
    tabel(['Jaar', 'Zaak', 'Grond', 'Uitkomst'],
          [['2001–02', '**Adobe**-eBooks: Sklyarov opgepakt na DEF CON; zaak tegen ElcomSoft', 'DMCA, strafrecht', 'Vrijspraak'],
           ['2020', 'Nintendo tegen de **Mario 64**-pc-port', 'DMCA-takedowns', 'Binaries offline, broncode bleef'],
           ['2021–23', 'Take-Two tegen **re3/reVC** (GTA III, Vice City)', 'Auteursrecht', 'Schikking, geheim'],
           ['2023–24', 'Bungie tegen **AimJunkies** (Destiny 2-cheats)', 'DMCA, contract, auteursrecht', '$ 4,4 miljoen (arbitrage)'],
           ['2024', 'Activision tegen **EngineOwning** (cheats)', 'DMCA: $ 200 × 72.328', '$ 14,5 miljoen'],
           ['2024', 'Nintendo tegen **Yuzu** (Switch-emulator)', 'DMCA: sleutels omzeilen', '$ 2,4 miljoen, schikking'],
           ['2026', 'Denuvo tegen **voices38** (cracks, 26 games)', 'DMCA', 'Loopt nog']], [12, 46, 22, 20], 27)
    + p('Patroon: zelden "decompileren" op zich, bijna altijd **beveiliging omzeilen** of een **contract**. En veel schikkingen, dus weinig precedenten.', 33, ROOD),
"""Tot slot de rechtszaken. Wat valt op als je ze naast elkaar legt?

2001. Dmitry Sklyarov, een Russische programmeur van ElcomSoft, gaf op DEF CON in Las Vegas een presentatie over de beveiliging van Adobe-eBooks. Zijn bedrijf verkocht software die die beveiliging verwijderde, wat in Rusland legaal was. De FBI arresteerde hem na zijn praatje. Adobe trok zijn klacht in, maar het Openbaar Ministerie ging door. Het werd een van de eerste strafzaken onder de DMCA, en de jury sprak ElcomSoft in 2002 vrij.

2020, Nintendo en de pc-versie van Mario 64: de verspreide binaries gingen offline, de broncode bleef.

2021. Take-Two, de uitgever van GTA, daagde de makers van re3 en reVC voor de rechter: reconstructies van GTA III en Vice City. Het werd een schikking met geheime voorwaarden.

Dan de cheats. Bij Bungie tegen AimJunkies getuigde de cheatontwikkelaar zelf dat hij reverse-engineeringtools aan het proces van Destiny 2 had gekoppeld. Dat werd een schending van de licentie, die reverse engineering verbood, en van de DMCA: 2.500 dollar per omzeiling, samen 4,4 miljoen. Activision kreeg 14,5 miljoen van EngineOwning: het wettelijke minimum van 200 dollar maal 72.328 downloads. Innen is een ander verhaal: de makers zitten in Duitsland.

Nintendo tegen Yuzu, 2024. De emulator zelf was niet het probleem, wel dat hij de decryptiesleutels van de console nodig had. Schikking: 2,4 miljoen dollar, het project stopte. En in september 2026 klaagde Denuvo een van de crackers aan, enkel op grond van de DMCA, omdat Denuvo de games zelf niet bezit.

Het patroon: bijna nooit gaat het over decompileren op zich. Het gaat over beveiliging omzeilen, over een contract dat reverse engineering verbiedt, of over code en assets die verspreid worden. En bijna alles eindigt in een schikking, waardoor er weinig precedenten zijn. Voor jou als ontwikkelaar: het doel en wat je verspreidt bepalen het risico, niet de techniek.""",
["Sklyarov 2001: opgepakt na DEF CON (Adobe-eBooks); ElcomSoft vrijgesproken 2002",
 "Mario 64 2020 · re3 2021–23 (schikking)",
 "AimJunkies: RE-tools gekoppeld aan Destiny 2 → contract + DMCA, $4,4 mln; EngineOwning $14,5 mln",
 "Yuzu 2024: sleutels omzeilen, $2,4 mln schikking; Denuvo v. voices38 2026 loopt",
 "Patroon: omzeilen of contract, niet decompileren op zich; veel schikkingen",
 "→ Case: mag je Photoshop nabouwen?"],
    bron='US v. Elcom (2002); TorrentFreak (2020–2026); Nintendo Life (03/2024); 9th Cir. nr. 23-35468', case='Recht'))
