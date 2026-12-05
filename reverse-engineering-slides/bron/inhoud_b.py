"""Slides deel B: verdediging, tooling, REA, AI-agents, wet en conclusie."""
from helpers import *

B = []

# ------------ verdediging ------------
B.append(divider('div-verdediging', 'Deel 5', 'Wat kan je ertegen doen?', 'Welke verdediging helpt waartegen?',
"""We draaien de rollen om. Je bent nu de ontwikkelaar die wil vermijden dat iemand het programma terugleest. Wat kan je doen, wat kost het en waartegen helpt het?""",
["Rollen omgedraaid: de ontwikkelaar verdedigt", "→ Eerst: tegen wie?"]))

B.append(slide('kb-dreiging', 'Eerst: tegen wie verdedig je?',
    row(card('Nieuwsgierige', 'Opent je app met een gratis tool en heeft een uur tijd.', size=38),
        card('Concurrent of cracker', 'Heeft dagen tijd, ervaring en goede tools.', size=38),
        rood('Gemotiveerd team', 'Maanden tijd, geld, en tegenwoordig ook AI.', size=38), gap=32, align='stretch')
    + spacer()
    + p('Het realistische doel: **kosten verhogen** en **tijd winnen**.', 46, ROOD)
    + p('"Onmogelijk maken" is geen haalbaar doel (zie deel 6). Een verdediging zonder **threat model** is weggegooid geld.', 36)
    + spacer(),
"""Voor je iets beveiligt, stel je de vraag: tegen wie? Een nieuwsgierige die je app met een gratis tool opent, hou je tegen met heel eenvoudige maatregelen. Een concurrent of cracker heeft dagen tijd en ervaring. Een gemotiveerd team, bijvoorbeeld een staat of een criminele groep, heeft maanden.

Dat heet een threat model, zoals je het ook kent uit de les over supply chain. Zonder threat model geef je geld uit aan bescherming die niemand tegenhoudt, of die niemand nodig heeft.

Het realistische doel is nooit: onmogelijk maken. Het is: de kost verhogen en tijd winnen. Een game die drie weken ongekraakt blijft na de lancering heeft zijn doel misschien al bereikt.""",
["Threat model: nieuwsgierige, concurrent/cracker, gemotiveerd team",
 "Doel: kosten verhogen en tijd winnen, niet onmogelijk maken",
 "Examen: waarom een threat model vooraf nodig is",
 "→ Case: wat levert drie maanden bescherming op?"], kern=True))

B.append(slide('technieken-1', 'Technieken (1/2): hygiëne en verbergen',
    tabel(['Techniek', 'Wat doet het?', 'Kost', 'Helpt tegen'],
          [['Strippen', 'Symbolen en debuginfo weg', 'Bijna niets', 'Meelezen met namen'],
           ['Minification, hernoemen', 'Namen vervangen (R8, terser)', 'Weinig', 'Snel begrip'],
           ['Native compileren', 'Geen bytecode meer (NativeAOT, GraalVM)', 'Grotere builds, minder reflectie', 'Bytecode-decompilers'],
           ['String encryption', 'Pas ontsleutelen bij gebruik', 'Wat snelheid', '`strings`, niet de debugger'],
           ['Packing', 'Versleuteld, uitpakken bij start', 'Antivirus slaat aan', 'Static analysis'],
           ['Anti-debug, anti-VM', 'Meekijken detecteren', 'Fragiel, stoort gebruikers', 'Dynamic analysis'],
           ['Integrity check', 'Aanpassingen opmerken', 'Complexiteit', 'Patchen']], [22, 34, 24, 20], 30),
"""De eerste groep technieken. Strippen en minificeren zijn goedkope hygiëne: doe het altijd. Bewaar de symbolen wel apart, want je hebt ze nodig om crashrapporten te lezen.

Native compileren haalt de bytecode weg. Een C#-programma met NativeAOT verhuist meteen een paar treden op de ladder. String encryption houdt het programma strings tegen, maar niet iemand met een debugger, want op het moment van gebruik is de tekst leesbaar.

Een packer versleutelt het hele programma en pakt het uit bij de start. Omdat malware dat ook doet, slaat antivirus er vaak op aan. Anti-debugtechnieken detecteren dat iemand meekijkt, maar zijn fragiel en storen soms echte gebruikers. En integrity check merkt dat iemand de code aangepast heeft.""",
["Strippen en minificeren: goedkope hygiëne, altijd doen (bewaar symbolen apart)",
 "NativeAOT/GraalVM: bytecode weg",
 "String encryption: helpt tegen strings, niet tegen debugger",
 "Packing en anti-debug: antivirus en echte gebruikers hebben er last van",
 "→ De zware technieken"]))

B.append(slide('kb-obfuscatie', 'Technieken (2/2): obfuscation',
    p('**Obfuscation** maakt code bewust moeilijk leesbaar, met **behoud van gedrag**.', 36)
    + row(col(h3('Origineel', 34), code('''
function korting(punten, ok) {
  let korting = 0;
  if (punten > 100) korting += 10;
  if (ok) korting += 25;
  return korting;
}
console.log(korting(150, true)); // 35''', 'js', 26),
              ul(['**Opaque predicate**: vaste uitkomst, moeilijk te bewijzen',
                  '**Substitution / MBA**: `a + b` wordt een lange formule',
                  '**Virtualization**: code wordt een eigen, onbekende bytecode'], size=30)),
          col(h3('Na control-flow flattening', 34), code('''
function korting(punten, ok) {
  let s = 3, korting = 0;
  while (s !== 0) switch (s) {
    case 3: s = punten > 100 ? 7 : 5; break;
    case 7: korting += 10; s = 5; break;
    case 5: s = ok ? 1 : 0; break;
    case 1: korting += 25; s = 0; break;
  }
  return korting;
}
console.log(korting(150, true)); // 35''', 'js', 26)), gap=48)
    + p('Zelfde gedrag, maar de **volgorde** zit nu verstopt in de state `s`.', 33, ROOD),
"""Obfuscation is code bewust moeilijk leesbaar maken, terwijl ze exact hetzelfde doet. We vergelijken de twee programma's. Kopieer ze allebei naar Node of de console van je browser: ze drukken allebei 35 af.

Links het origineel, in JavaScript. punten is een getal, ok is true als de code klopt. Je leest het van boven naar onder: nul, misschien plus 10, misschien plus 25, klaar. De volgorde van de regels is de volgorde van de uitvoering.

Rechts hetzelfde, maar flattened. let s is 3: s is de state, een getal dat zegt welk blok nu aan de beurt is. 3 is gewoon een willekeurig startnummer. while s niet nul: blijf draaien tot s nul wordt; nul betekent klaar. De switch kiest het blok dat bij s hoort.

Case 3 is de eerste if. Vraagteken-dubbelpunt is een verkorte if: is punten groter dan 100, dan wordt s 7, anders 5. Het blok doet zelf niets, het beslist enkel waar we daarna heen gaan. Case 7 telt er 10 bij en gaat altijd naar 5. Case 5 is de tweede if: klopt de code, dan naar 1, anders naar 0, het einde. Case 1 telt er 25 bij en stopt. break springt uit de switch, en de while begint opnieuw met de nieuwe s.

Volg het samen op het bord. Met 150 punten en de juiste code: 3, 7, 5, 1, stop: 35. Met 50 punten en een foute code: 3, 5, stop: 0. Laat de zaal 50 punten met de juiste code doen: 3, 5, 1, stop: 25.

Wat is er nu moeilijker? Links toont de structuur de bedoeling. Rechts staan alle blokken naast elkaar, en de volgorde van de cases zegt niets. Wie wil weten wat na wat komt, moet alle waarden van s volgen. Een control-flow graph wordt een platte waaier in plaats van een herkenbare boom: vandaar flattening. In echte code zijn dat honderden states, en wordt de volgende s berekend met een formule in plaats van een leesbaar getal.

Merk ook op wat er niet verborgen is: 100, 10 en 25 staan er nog altijd. Flattening verbergt structuur, geen constanten. Daarom combineert men technieken. Een opaque predicate voegt een voorwaarde toe die altijd dezelfde uitkomst heeft maar moeilijk te bewijzen is. Bij substitution wordt a plus b een lange formule. De zwaarste is virtualization: de code wordt een eigen bytecode met een eigen interpreter. Wie decompileert, ziet enkel die interpreter.""",
["s = state: welk blok is aan de beurt; 0 = klaar",
 "3: eerste if (7 of 5) · 7: +10 → 5 · 5: tweede if (1 of 0) · 1: +25 → 0",
 "Op het bord: (150, juist) 3-7-5-1 → 35; (50, fout) 3-5 → 0; (50, juist) 3-5-1 → 25",
 "Verborgen: de volgorde. Niet verborgen: 100, 10 en 25",
 "Examen: flattening en virtualization uitleggen",
 "→ Wat doe je in de praktijk?"], kern=True))

B.append(slide('kb-praktijk', 'Wat doe je in de praktijk?',
    ul(['**Geen geheimen in de client**: geen API-sleutels, geen wachtwoorden, geen kortingscodes',
        '**Beslis op de server**: prijzen, rechten, licenties',
        '**Strip** release-builds; geen source maps of debuginfo meeleveren',
        '**Maak het herroepbaar**: korte tokens, sleutels per gebruiker',
        '**Pas dan obfuscation**, enkel op het kleine deel dat het waard is, en **meet** de kost',
        '**Hardware** voor sleutels: secure enclave, TPM',
        '**Juridisch**: licentie, auteursrecht, bedrijfsgeheim'], size=38, ordered=True)
    + groen('Onze kortingscode', 'hoort niet *beter verstopt* te worden. Ze hoort **niet in de client**.', size=36, flex='none'),
"""Wat doe je in de praktijk, in volgorde van belang? Eén: geen geheimen in de client. Geen API-sleutels, geen wachtwoorden, geen kortingscodes. Twee: beslis op de server. De client toont, de server beslist. Drie: strip je release-builds en lever geen source maps mee.

Vier: maak het herroepbaar. Als een sleutel uitlekt, moet je ze kunnen intrekken zonder al je gebruikers te treffen. Pas op nummer vijf komt obfuscation, en enkel voor het kleine stuk dat het waard is. Zes: gebruik hardware voor sleutels. Zeven: vergeet de juridische bescherming niet.

Terug naar ons voorbeeld. Hoe moeten we die kortingscode beter verstoppen? Verkeerde vraag. Ze hoort niet in de client. De client stuurt de ingegeven code naar de server, en de server zegt ja of nee.""",
["Volgorde: geen geheimen in client → server beslist → strippen → herroepbaar → obfuscation",
 "Hardware voor sleutels; juridische bescherming",
 "Kortingscode hoort niet in de client",
 "Examen: de juiste volgorde motiveren",
 "→ Case: games die de client vertrouwden"], kern=True))

# ------------ waarom moeilijk ------------
B.append(divider('div-waarom', 'Deel 6', 'Waarom is het zo moeilijk tegen te gaan?', 'Waarom wint de aanvaller uiteindelijk?',
"""Alle technieken van daarnet hebben één gemeenschappelijk probleem. In dit deel kijken we waarom bescherming in de client nooit volledig kan zijn: praktisch, economisch en wiskundig.""",
["Waarom bescherming in de client nooit volledig is", "→ Het fundamentele probleem"]))

B.append(slide('kb-mate', 'Het fundamentele probleem',
    p('**De processor moet de code kunnen uitvoeren.** Wat de processor kan lezen, kan de eigenaar van de processor ook lezen.', 42, ROOD)
    + tabel(['Verdediger', 'Aanvaller'],
            [['Moet **alles** beschermen', 'Heeft **één** gat nodig'],
             ['Moet het **vóór** de release goed doen', 'Heeft daarna onbeperkt tijd'],
             ['Mag de gebruiker niet storen', 'Mag traag en omslachtig werken'],
             ['Betaalt de kost bij **elke** uitvoering', 'Betaalt **één keer** en deelt het resultaat'],
             ['Moet alles laten werken', 'Moet enkel het interessante begrijpen']], [50, 50], 34)
    + p('**White-box** of *man-at-the-end*: de inbreker bezit het slot, de sleutel én de werkplaats.', 34, '#595959'),
"""Het fundamentele probleem past in één zin. De processor moet de code kunnen uitvoeren. Hoe je de code ook versleutelt, op een bepaald moment moet elke instructie in leesbare vorm bij de processor aankomen. Wat de processor kan lezen, kan de eigenaar van de processor ook lezen.

Dat heet een white-box-situatie, of man-at-the-end. Vergelijk het met een slot waarvan de inbreker het slot, de sleutel en een volledig uitgeruste werkplaats bezit.

De tabel toont de asymmetrie. De verdediger moet alles beschermen, de aanvaller heeft één gat nodig. De verdediger moet het vóór de release goed doen, de aanvaller heeft daarna onbeperkt tijd. En het economische verschil: de verdediger betaalt de prestatiekost bij elke uitvoering, bij elke gebruiker. De aanvaller betaalt één keer en deelt het resultaat met iedereen.""",
["Processor moet code lezen → eigenaar kan dat ook",
 "White-box / man-at-the-end",
 "Asymmetrie: alles vs één gat, vooraf vs onbeperkt, elke keer vs één keer",
 "Examen: de asymmetrie uitleggen",
 "→ Case: de strijd om de laagste laag"], kern=True))

B.append(slide('kb-barak', 'Wat zegt de wiskunde?',
    row(rood('Virtual black-box: onmogelijk (Barak e.a., 2001)',
             'Ideaal: uit de verborgen code leer je **niets meer** dan uit het gebruik als zwarte doos. Bewezen: er bestaan functies waarvoor **geen enkele** obfuscator dat kan.', size=36),
        groen('Indistinguishability obfuscation: kan (Jain, Lin, Sahai, 2020)',
              'Zwakker: twee even grote programma\'s met **hetzelfde gedrag** zijn daarna niet te onderscheiden. Theoretische doorbraak, voor gewone software **veel te traag**.', size=36), gap=40, align='stretch')
    + spacer()
    + p('Let op wat Barak **niet** zegt: niet dat elk programma gemakkelijk te kraken is, wel dat er **geen algemene methode** bestaat die alles perfect verbergt.', 38, ROOD)
    + spacer(),
"""Kan perfecte obfuscation bestaan? In 2001 bewees een groep rond Boaz Barak dat het in het algemeen niet kan. Hun ideaal heet virtual black-box. Stel dat je een programma enkel als zwarte doos kan gebruiken: invoer erin, uitvoer eruit. Perfecte obfuscation zou betekenen dat je uit de verborgen code niets meer leert dan dat. Ze construeerden functies waarvoor geen enkele obfuscator dat kan waarmaken.

Er bestaat een zwakkere vorm: indistinguishability obfuscation. In 2020 toonden Jain, Lin en Sahai dat die kan bestaan, op basis van vier gangbare cryptografische aannames. Ze garandeert enkel dat je twee programma's met hetzelfde gedrag nadien niet kan onderscheiden. Een grote doorbraak, maar in de praktijk veel te traag.

Let goed op wat Barak niet zegt. Het bewijs zegt niet dat elk programma gemakkelijk te kraken is. Het zegt dat er geen algemene methode bestaat die alles perfect verbergt.""",
["Barak 2001: virtual black-box in het algemeen onmogelijk",
 "Jain-Lin-Sahai 2020: iO kan, op basis van vier aannames; onbruikbaar traag",
 "Niet: alles is gemakkelijk te kraken. Wel: geen algemene perfecte methode",
 "Examen: correct weergeven wat het resultaat wel en niet zegt",
 "→ De prijs van bescherming"], kern=True, bron='ePrint 2001/069; ePrint 2020/1003'))

B.append(slide('prijs', 'De sterkste bescherming, en haar prijs',
    tabel(['Zelfde programma\'s', 'Instructies'],
          [['Origineel', '1.125'], ['VMProtect 3.5', '± 531.790'], ['Themida 3.1', 'meer dan 5.000.000']], [50, 50], 36)
    + row(groot_getal('17 / 28', 'beschermde binaries: control flow **volledig** hersteld door Pushan', size=96),
          groot_getal('988 / 1.000', 'met Tigress beschermde binaries volledig geanalyseerd', size=96), gap=60)
    + ul(['Trager, groter, onleesbare crashrapporten, **antivirus** slaat aan',
          'Kan **echte lekken verbergen** voor wie ze wil melden',
          '**Kerckhoffs** (1883): een systeem moet veilig blijven als alles behalve de sleutel bekend is'], size=33),
"""Virtualization is de sterkste gangbare techniek. Wat kost dat? Pushan, een onderzoek van maart 2026, gebruikte kleine programma's van samen 1.125 instructies. Onder VMProtect werden dat er meer dan een half miljoen, onder Themida meer dan vijf miljoen. Dat kan je je enkel veroorloven voor een heel klein stukje van je programma.

En hoeveel kreeg je ervoor terug? Pushan herstelde bij zeventien van de achtentwintig beschermde binaries de control flow volledig. Bij duizend binaries beschermd met Tigress lukte de analyse in 988 gevallen.

Er zijn nog andere kosten. Crashrapporten worden onleesbaar. Antivirus vertrouwt je niet. En je kan echte lekken verbergen voor de mensen die ze willen melden. Kerckhoffs zei het in 1883 al voor cryptografie: een systeem moet veilig blijven als alles behalve de sleutel bekend is.""",
["1.125 instructies → ± 531.790 (VMProtect) → > 5 miljoen (Themida)",
 "Pushan: 17 van 28 volledig; Tigress 988 van 1.000",
 "Nevenkosten: snelheid, crashrapporten, antivirus, verborgen lekken",
 "Kerckhoffs 1883",
 "→ Case: zelfs met eigen hardware"], bron='Pushan, arXiv 2603.18355 (03/2026)'))

# ------------ tooling ------------
B.append(divider('div-tools', 'Deel 7', 'De klassieke tooling', 'Welk gereedschap voor welk bestand?',
"""Voor we bij REA komen, moeten we het gereedschap kennen dat REA aanstuurt. Dit deel is een overzicht van de gereedschapskist.""",
["Het gereedschap dat REA straks aanstuurt", "→ Decompilers voor machinecode"]))

B.append(slide('tools-native', 'Decompilers voor machinecode',
    tabel(['Tool', 'Licentie', 'Sterk in'],
          [['Ghidra (NSA, 2019)', 'Open source', 'Veel architecturen, scripts, headless, samenwerken'],
           ['IDA Pro + Hex-Rays', 'Commercieel', 'De klassieke reference; FLIRT-signatures; Rust in 9.5'],
           ['Binary Ninja', 'Commercieel', 'Goede API, meerdere IR-lagen'],
           ['Hopper', 'Commercieel, demo', 'macOS en Linux; Objective-C (gebruikt in deze les)'],
           ['radare2 / Rizin + Cutter', 'Open source', 'Commandoregel en scripting'],
           ['angr', 'Open source', 'Symbolische uitvoering in Python'],
           ['Kuna', 'Open source', 'Eén uitvoerbaar bestand, gemakkelijk te automatiseren']], [28, 22, 50], 33)
    + p('Begin met triage: `file`, `strings`, `nm`, `otool`/`readelf`, Detect It Easy.', 34, ROOD),
"""De grote decompilers voor machinecode. Ghidra werd ontwikkeld door de Amerikaanse NSA en in 2019 vrijgegeven als open source. Het ondersteunt heel veel processoren en je kan het automatiseren. Versie 12.2 verscheen in oktober 2026 en vraagt JDK 25. IDA Pro is de klassieke commerciële reference. Binary Ninja en Hopper zijn andere commerciële opties; Hopper gebruikten wij voor deze les. Radare2 en zijn afsplitsing Rizin zijn open source en werken vooral op de commandoregel. Angr is een onderzoeksplatform voor symbolische uitvoering. Kuna is nieuw en bestaat uit één uitvoerbaar bestand, wat automatiseren gemakkelijk maakt.

Je begint nooit met een decompiler. Je begint met triage: kijk met file, strings en nm wat je in handen hebt.""",
["Ghidra, IDA, Binary Ninja, Hopper, radare2/Rizin, angr, Kuna",
 "Ghidra en Rizin gratis; IDA de commerciële reference",
 "Eerst triage: file, strings, nm, otool/readelf",
 "→ Andere platformen"], bron='GitHub-releases en productsites, geraadpleegd 30/11/2026'))

B.append(slide('kb-tools-keuze', 'Welk gereedschap voor welk bestand?',
    tabel(['Je hebt ...', 'Gebruik ...'],
          [['`.dll` / `.exe` van .NET', '**ILSpy**, **dnSpyEx**'],
           ['`.jar` / `.class`', '**CFR**, **Vineflower**'],
           ['`.apk`', '**JADX** (code), **Apktool** (resources)'],
           ['`.pyc`', '`dis`, **pycdc**'],
           ['JavaScript, `.asar` (Electron)', 'Prettier, **wakaru**, webcrack, `asar`, source maps'],
           ['`.wasm`', '**WABT** (`wasm2wat`, `wasm-decompile`)'],
           ['Firmware', '**binwalk**, **unblob**, daarna Ghidra'],
           ['Draaiend programma', '**GDB/LLDB**, x64dbg, **Frida**, Wireshark, mitmproxy, DevTools'],
           ['Twee versies', '**BinDiff**, **Diaphora**']], [38, 62], 32)
    + p('Een .NET-bestand in Ghidra is het verkeerde gereedschap. Een Rust-binary in ILSpy ook.', 33, ROOD),
"""Deze tabel beantwoordt de praktische vraag: je krijgt een bestand, wat nu? Voor .NET gebruik je ILSpy of dnSpyEx. Voor Java CFR of Vineflower. Een Android-app open je met JADX voor de code en Apktool voor de resources. Voor JavaScript en Electron heb je formatteerders en tools zoals wakaru, die een bundel terug opsplitsen in modules.

Voor WebAssembly ken je WABT misschien uit het labo. Firmware pak je eerst uit met binwalk of unblob. Voor een draaiend programma heb je debuggers, Frida om functies te onderscheppen, en Wireshark of mitmproxy voor het netwerkverkeer. En om twee versies te vergelijken bestaan BinDiff en Diaphora.

Het principe: eerst weten wat je hebt, dan pas kiezen. Een .NET-bestand in Ghidra openen kan, maar je gooit alle metadata weg die ILSpy wel gebruikt.""",
["Per bestandstype een andere tool",
 ".NET: ILSpy; Java: CFR; Android: JADX; Wasm: WABT; firmware: binwalk",
 "Dynamisch: GDB/LLDB, Frida, Wireshark; diff: BinDiff, Diaphora",
 "Examen: voor een gegeven bestand de juiste tool kiezen",
 "→ Hoe werkt een decompiler vanbinnen?"], kern=True))

B.append(slide('kb-decompiler', 'Hoe werkt een decompiler vanbinnen?',
    flow(card('1. Laden', 'PE, ELF, Mach-O', size=31), card('2. Disassembleren', 'bytes → instructies', size=31),
         card('3. Liften', 'instructies → IR', size=31), card('4. CFG', 'basic blocks en jumps', size=31))
    + flow(card('5. Dataflow', 'registers → variabelen', size=31), card('6. Types', 'adres, getal, struct?', size=31),
           card('7. Structureren', 'goto → if, while', size=31), groen('8. Uitvoer', 'pseudocode', size=31))
    + spacer()
    + ul(['Een **compiler in omgekeerde richting**',
          'De **IR** (bij Ghidra *P-Code*) vermijdt dat je alles per processor moet schrijven: zelfde idee als in de WebAssembly-les',
          'Stap 1 tot 4 zijn grotendeels **feiten**, stap 5 tot 7 zijn **heuristieken**: daar ontstaan fouten'], size=35),
"""Hoe werkt een decompiler vanbinnen? In acht stappen. Hij laadt het bestand en zet bytes om naar instructies. Dan volgt liften: de instructies worden omgezet naar een intermediate representation, kortweg IR. Bij Ghidra heet die P-Code. Waarom? Dezelfde reden als in de les over WebAssembly: met een IR hoef je de rest maar één keer te schrijven, voor alle processoren samen.

Daarna tekent hij de control-flow graph: welke blokken zijn er en hoe springen ze naar elkaar. Dataflow-analyse maakt van registers variabelen. Dan raadt hij de types, en ten slotte zet hij jumps om naar if en while.

Het is een compiler in omgekeerde richting. De eerste stappen zijn grotendeels feiten, al zagen we dat ook function boundaries fout kunnen gaan. De latere stappen zijn heuristieken, en daar ontstaan de meeste fouten.""",
["Laden → disassembleren → liften (IR) → CFG → dataflow → types → structureren → uitvoer",
 "Compiler in omgekeerde richting; IR zoals bij Wasm/LLVM",
 "Begin = grotendeels feiten, einde = heuristieken",
 "Examen: de stappen in volgorde uitleggen",
 "→ Praktijk: Adobe-software die blijft leven"], kern=True))

# ------------ REA ------------
B.append(divider('div-rea', 'Trend 1', 'REA: reverse engineer anything', 'Wat doet REA eigenlijk allemaal?',
"""Nu de trend waar het dit jaar over gaat. Al dat gereedschap vroeg tot nu toe een ervaren mens. REA geeft het aan een AI-agent. We bekijken wat het is, welke tools het gebruikt, hoe het werkt, wat het allemaal doet, en wat onafhankelijke metingen erover zeggen.""",
["Al het gereedschap in handen van een AI-agent", "→ Wat is REA?"]))

B.append(slide('kb-rea', 'Wat is REA?',
    p('**REA** (*Reverse Engineer Anything*) is een open-source **orchestration layer** die reverse-engineeringtools beschikbaar maakt voor **AI-agents**.', 37)
    + row(card('De skill', '`reverse-engineer-anything`: een map Markdown met **instructies**. Welke tool voor welk bestand? Hoe bewijs je iets? Voert zelf niets uit.', size=34),
          groen('De MCP-server en CLI', '`rea-agents` op npm: de **tools** zelf. Via MCP aangeroepen door een agent, of rechtstreeks in de terminal.', size=34), gap=32, align='stretch')
    + ul(['MIT-licentie, TypeScript; repository sinds **14 april 2026**, versie **7.0.0** op 30 november 2026',
          '± **484.000** GitHub-sterren op 30/11/2026: een maat voor **aandacht**, niet voor kwaliteit',
          'Werkt met Claude Code, Codex, Cursor, VS Code, Gemini CLI, ...'], size=33)
    + rood('Misverstand', 'Enkel de skill installeren geeft je **instructies, geen tools**. En REA **decompileert zelf geen machinecode**.', size=32, flex='none'),
"""REA staat voor Reverse Engineer Anything. Het is een open-sourceproject van dit jaar dat reverse-engineeringtools beschikbaar maakt voor AI-agents.

Er zijn twee onderdelen die je uit elkaar moet houden. De skill is een map met Markdown-bestanden: instructies voor de agent. Welke tool hoort bij welk bestand, hoe bewijs je een conclusie, wanneer moet je stoppen? Een skill voert zelf niets uit. De MCP-server bevat de tools. MCP, het Model Context Protocol, is de standaard waarmee een agent externe tools ontdekt en aanroept. Je zag het al in de les over GraphQL. Dezelfde tools zijn ook via de terminal te gebruiken.

Het project is razend populair: bijna een half miljoen sterren volgens GitHub. Dat meet aandacht en geen kwaliteit. En onthoud het grootste misverstand: REA decompileert zelf geen machinecode. Het stuurt andere tools aan.""",
["Orchestration layer: RE-tools voor AI-agents; MIT, sinds april 2026, v7.0.0",
 "Skill = instructies (Markdown); MCP-server/CLI = tools",
 "Sterren meten aandacht, geen kwaliteit",
 "REA decompileert zelf geen machinecode",
 "Examen: verschil tussen skill en MCP-server",
 "→ De architectuur"], kern=True, bron='github.com/morluto/rea (30/11/2026)'))

B.append(slide('kb-rea-architectuur', 'Hoe zit REA in elkaar?',
    flow(card('Jij', 'een vraag', size=32), card('AI-agent', 'leest de **skill** en kiest', size=32),
         rood('REA-server', 'lokaal, Node.js, via **MCP** of CLI', size=32), groen('Evidence', 'resultaat + herkomst + beperkingen', size=32))
    + p('Achter de REA-server:', 36, bold=True)
    + '<div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:24px">'
    + card('Eigen parsers', 'PE/ELF/Mach-O-headers, .NET-metadata, JavaScript, ASAR, plist, ROM\'s', size=32)
    + card('Providers', '**Hopper**, **Ghidra**, **IDA** of **Kuna** decompileren', size=32)
    + card('Specialisten', 'JADX, Apktool, WABT, Binwalk, Unblob, pwntools, YARA', size=32)
    + card('Runtime', 'Browser en Electron (CDP), LLDB, GDB, Frida', size=32)
    + '</div>' + spacer()
    + p('De **provider** decompileert, **REA** vraagt en bewijst, de **agent** redeneert, **jij** controleert.', 38, ROOD),
"""Zo zit REA in elkaar. Jij stelt een vraag aan je agent. De agent leest de skill en kiest een tool. Die vraag gaat naar de REA-server, een Node-programma dat lokaal draait. Het antwoord komt terug als een Evidence-record: het resultaat, met de herkomst en de beperkingen erbij.

Achter de server zitten vier groepen. Eén: eigen parsers, voor formaten waar geen decompiler nodig is, zoals headers, .NET-metadata en JavaScript. Twee: providers. Dat is REA's woord voor een decompiler: Hopper, Ghidra, IDA of Kuna. Drie: gespecialiseerde tools zoals JADX voor Android en Binwalk voor firmware. Vier: runtimetools, om te kijken wat een draaiend programma doet.

De taakverdeling onthoud je zo: de provider decompileert, REA vraagt en bewijst, de agent redeneert, en jij controleert.""",
["Jij → agent (skill) → REA-server (MCP/CLI) → Evidence",
 "Vier groepen: eigen parsers, providers, specialisten, runtime",
 "Provider decompileert, REA vraagt en bewijst, agent redeneert, jij controleert",
 "Examen: de architectuur kunnen tekenen",
 "→ Welke tools precies?"], kern=True, bron='github.com/morluto/rea, docs/'))

B.append(slide('rea-tools', 'Welke tools gebruikt REA?',
    tabel(['Doelwit', 'Tool achter REA', 'Meegeleverd?'],
          [['Native binary', '**Hopper**, **Ghidra**, **IDA** (via MCP), **Kuna**', 'Nee (Hopper optioneel via setup)'],
           ['.NET: metadata en CIL', 'Eigen statische parser', 'Ja'],
           ['JavaScript, ASAR, Electron', 'Eigen analyse (Babel, source maps), wakaru', 'Ja'],
           ['Android', '**JADX** + JDK, **Apktool**', 'Nee'],
           ['Firmware', '**Binwalk**, **Unblob**', 'Nee'],
           ['WebAssembly', '**WABT**', 'Nee'],
           ['ELF en crashdumps', '**pwntools**, GDB/pwndbg', 'Nee'],
           ['Draaiend: web, native', 'Chrome DevTools Protocol, **LLDB**, **GDB**, **Frida**', 'Nee'],
           ['Extra', 'objdump, Rizin/Cutter, YARA, mitmproxy; evmole (EVM)', 'Enkel evmole']], [26, 48, 26], 30)
    + p('`inspect_rust_binary` **decompileert geen Rust**: het leest afhankelijkheden (`cargo-auditable`) en de compilercommit.', 31, ROOD),
"""Welke tools gebruikt REA precies? Voor native binaries één van vier decompilers. Die zijn niet meegeleverd: je moet ze zelf hebben, en voor de commerciële ook een licentie. Enkel Hopper kan de setup voor je installeren, na je toestemming.

Voor .NET en JavaScript heeft REA eigen parsers. Daar heb je dus geen decompiler voor nodig. Android loopt via JADX en een JDK, firmware via Binwalk en Unblob, WebAssembly via WABT. Voor draaiende programma's gebruikt het het Chrome DevTools Protocol, LLDB, GDB en Frida.

Let op de naam inspect_rust_binary. Die klinkt als een Rust-decompiler, maar is dat niet. Ze leest de lijst van afhankelijkheden, en enkel als het programma met cargo-auditable gebouwd werd, en zoekt de commit van de compiler. Rust-code lezen gebeurt nog altijd via Hopper, Ghidra, IDA of Kuna.""",
["Native: Hopper, Ghidra, IDA, Kuna (zelf voorzien)",
 ".NET en JavaScript: eigen parsers, geen decompiler nodig",
 "Android: JADX/Apktool; firmware: Binwalk/Unblob; Wasm: WABT; runtime: CDP, LLDB, GDB, Frida",
 "inspect_rust_binary is geen Rust-decompiler",
 "→ Wat kunnen die tools allemaal?"], bron='REA 7.0.0: docs/reference/supported-targets.md, docs/rust-binaries.md'))

B.append(slide('rea-werkwoorden', 'Wat kan REA allemaal? 139 tools, negen werkwoorden',
    tabel(['Soort', 'Vraag', 'Voorbeelden'],
          [['inspect', 'Wat is dit?', '`inspect_managed_artifact`, `inspect_macho`, `inspect_plist`'],
           ['list / search', 'Waar moet ik kijken?', '`list_procedures`, `search_strings`'],
           ['analyze / decompile', 'Wat doet deze functie?', '`analyze_function`, `procedure_pseudo_code`'],
           ['trace', 'Hoe hangt het samen?', '`trace_call_path`, `trace_application_feature`, `xrefs`'],
           ['observe / capture', 'Wat gebeurt er bij het draaien?', '`observe_native_calls`, `observe_web_session`'],
           ['compare', 'Wat is er veranderd?', '`compare_application_versions`, `compare_functions`'],
           ['annotate', 'Wat heb ik begrepen?', '`set_address_name`, `comment`'],
           ['verify', 'Klopt mijn reconstructie?', '`verify_reconstruction`, obligation ledger'],
           ['bewijs', 'Wat weet ik (niet)?', '`export_evidence_bundle`, `record_unknown`']], [22, 32, 46], 30)
    + p('Versie 6.3.0: 139 MCP-tools. Op onze machine, met enkel Hopper en zonder open bestand: **59 beschikbaar**.', 31, '#595959'),
"""Wat doet REA allemaal? De versie op onze machine, 6.3.0, biedt 139 tools. Dat lijkt onoverzichtelijk, maar ze volgen een vast patroon van werkwoorden, en die komen overeen met vragen van een analist.

Inspect: wat is dit? List en search: waar moet ik kijken? Analyze en decompile: wat doet deze functie? Trace: hoe hangt het samen, van knop tot functie? Observe en capture: wat gebeurt er tijdens het draaien? Compare: wat is er veranderd tussen twee versies? Annotate: geef namen en commentaar. Verify: klopt mijn reconstructie? En ten slotte bewijs: exporteer alles wat je weet, en noteer wat je niet weet.

Niet alles werkt altijd. Op onze machine, met enkel Hopper ingesteld en nog geen bestand geopend, waren er 59 beschikbaar. De tool binary_session vertelt per tool waarom ze niet werkt en wat je kan doen.""",
["139 tools in 6.3.0; negen soorten werkwoorden = vragen van een analist",
 "inspect, list/search, analyze, trace, observe, compare, annotate, verify, bewijs",
 "59 beschikbaar op onze machine zonder open bestand; binary_session zegt waarom",
 "→ Hoe verloopt een onderzoek?"], bron='binary_session, REA 6.3.0, eigen machine (30/11/2026)'))

B.append(slide('kb-rea-werkwijze', 'Hoe werkt REA? De werkwijze uit de skill',
    '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px">'
    + card('1. Routeer eerst', 'ASAR → `analyze_javascript_application`; .NET → `inspect_managed_artifact`; native → `open_binary`', size=34)
    + card('2. Samenvatting eerst', 'Kleinste nuttige overzicht; niets herhalen', size=34)
    + card('3. Volg één vraag', 'string → xref → functie → callers', size=34)
    + card('4. Bevestig', 'Met het **soort bewijs** dat de vraag vereist', size=34)
    + card('5. Houd een register bij', 'Conclusies met Evidence-ID, en onbekenden', size=34)
    + groen('6. Sluit af', 'Beantwoord, deels, of open?', size=34) + '</div>'
    + spacer()
    + p('Is er gewoon **broncode**? Dan gebruik je REA **niet**. Statische code bewijst nooit dat iets **uitgevoerd** werd.', 36, ROOD),
"""Hoe werkt een onderzoek met REA? De skill schrijft een werkwijze voor die sterk lijkt op de zes stappen uit deel twee.

Eén: routeer eerst. Bepaal wat voor bestand het is en kies de juiste ingang. Twee: begin met een samenvatting, en herhaal geen aanroepen. Drie: volg één vraag van begin tot einde, van string naar functie naar callers. Vier: bevestig met het juiste soort bewijs. Wil je beweren dat iets gebeurt, dan heb je runtimebewijs nodig. Statische code bewijst enkel dat het kan gebeuren. Vijf: houd een register bij. Zes: sluit af, en zeg eerlijk welke vragen open bleven.

Er staat ook iets in over wanneer je het niet gebruikt. Heb je gewoon de broncode, lees dan de broncode. REA is bedoeld voor wat geleverd werd zonder bron.""",
["Routeren → samenvatting → één vraag volgen → bevestigen → register → afsluiten",
 "Statisch bewijs ≠ bewijs van uitvoering",
 "Broncode beschikbaar? Geen REA gebruiken",
 "Examen: de zes stappen en waarom stap 4 belangrijk is",
 "→ Evidence"], kern=True, bron='SKILL.md, reverse-engineer-anything 6.3.0'))

B.append(slide('kb-evidence', 'Evidence: het hart van REA',
    row(col(code('''
{
  "evidence_id": "ev_8cec38e319d9…",
  "subject": { "name": "rs-strip",
    "digest": { "sha256": "edae8516e7e7…" } },
  "provider": { "id": "hopper" },
  "operation": "search_strings",
  "parameters": { "pattern": "AP-2026" },
  "normalized_result": [],
  "confidence": "observed",
  "authority": "shipped-artifact",
  "limitations": [
    "Results depend on Hopper's …"
  ]
}''', 'json', 25), flex='1.1'),
        col(ul(['**Hash**: over welk bestand, exact?', '**Provider**: wie zegt dit?', '**Operatie**: herhaalbaar',
                '**Confidence**: gezien (`observed`), berekend (`derived`) of vermoed (`inferred`)',
                '**Authority**: bestand of uitvoering?', '**Limitations**: wat bewijst dit niet?'], size=32),
            rood('Controleerbaar is niet hetzelfde als juist', 'Resultaat: niets gevonden. Toch controleert het programma exact deze code.', size=31)), gap=44),
"""Dit is het hart van REA: het Evidence-record. Dit voorbeeld is echt, maar ingekort: de hashes zijn afgekapt, provider en parameters hebben in het echt meer velden, en er staan meer beperkingen in. Het formaat is JSON: namen links, waarden rechts. We zochten AP-2026 in de stripped Rust-binary. We lopen de velden af.

evidence_id: een uniek nummer voor dit resultaat. De agent verwijst ernaar in zijn verslag, zoals een voetnoot. Wie twijfelt, zoekt het nummer op.

subject: waarover gaat het? name is de bestandsnaam, maar die kan iedereen wijzigen. Daarom staat er een sha256-digest bij, een vingerafdruk van de inhoud. Verandert één byte, dan verandert de hash. Zo weet je dat het bewijs over exact dit bestand gaat.

provider: wie zegt dit? Hier Hopper. Ghidra zou een ander antwoord kunnen geven.

operation en parameters: welke vraag werd gesteld? search_strings met het patroon AP-2026. Met deze twee velden kan je dezelfde vraag opnieuw stellen.

normalized_result: het antwoord. De rechte haken zijn een lege lijst: niets gevonden. Dat is iets anders dan een fout: de zoekopdracht is gelukt, maar leverde niets op.

confidence observed: de tool heeft dit rechtstreeks vastgesteld. Het zegt iets over hoe we het weten. derived betekent berekend uit andere resultaten, inferred betekent vermoed.

authority shipped-artifact: het komt uit het geleverde bestand, niet uit een uitvoering. We weten dus niets over wat er tijdens het draaien gebeurt.

limitations: wat bewijst dit niet? Het resultaat hangt af van de analyse die Hopper maakte. In het volledige record staat bijvoorbeeld ook dat Hopper lange teksten in stukken kan splitsen.

Waarom al die moeite? Een taalmodel klinkt even zeker over wat het las als over wat het verzon. Met een Evidence-ID kan een mens elke uitspraak nakijken.

Laat de zaal nu twee zinnen vergelijken. Zin één: Hopper vond in dit bestand geen string AP-2026. Die zin is bewezen. Zin twee: dit programma controleert niet op AP-2026. Die zin is fout, dat zagen we daarstraks. De stap van zin één naar zin twee is een redenering van de agent, en die staat niet in het record. Evidence bewijst dat een tool iets meldde, niet dat de conclusie klopt.""",
["subject + sha256: exact dit bestand; provider: wie zegt het; operation + parameters: herhaalbaar",
 "normalized_result [] = gelukt, maar niets gevonden (geen fout)",
 "observed / derived / inferred; authority = bestand, geen uitvoering",
 "Zin 1 'Hopper vond geen string' = bewezen; zin 2 'het programma controleert er niet op' = fout",
 "Examen: de velden uitleggen; controleerbaar ≠ juist",
 "→ Wat zagen we zelf?"], kern=True, bron='eigen proef, REA 6.3.0 + Hopper (30/11/2026), ingekort'))

B.append(slide('rea-proef', 'Onze eigen proef met REA',
    tabel(['Stap', 'REA-tool', 'Resultaat'],
          [['C openen', '`open_binary`', 'Mach-O, arm64, SHA-256'],
           ['Functies', '`list_procedures`', '5 procedures; `main` heet `EntryPoint`'],
           ['Decompileren', '`procedure_pseudo_code`', 'Volledige logica en de code'],
           ['Rust openen', '`binary_overview`', '711 procedures, 154 strings'],
           ['Zoeken', '`search_strings`, `search_procedures`', '**Niets** voor "AP-2026" en "korting"'],
           ['Rust decompileren', '`procedure_pseudo_code`', '4.028 regels; logica in de eerste veertig'],
           ['C#', '`inspect_managed_artifact`', 'Volledige metadata; **geen** C#-code']], [22, 36, 42], 33)
    + rood('Eerlijke kanttekening', 'Bij Rust gaven **wij** het adres op, want we hadden de niet-stripped versie ernaast. In het echt moet je die ene functie uit 711 zelf vinden.', size=32, flex='none'),
"""Dit is wat we zelf deden met REA en Hopper. Bij C ging alles vlot: openen, vijf procedures, en de volledige logica met de code.

Bij Rust werd het lastiger. Zevenhonderdelf procedures. Zoeken op AP-2026 en op korting leverde niets op. De pseudocode van de functie was vierduizend regels lang, al stond de echte logica in de eerste veertig.

Bij C# gaf REA de volledige metadata: types, methodes, references, zonder iets uit te voeren. Maar geen C#-code. Daarvoor heb je ILSpy nodig.

En nu de eerlijke kanttekening. Bij Rust wisten wij het adres van de functie al, omdat we de niet-stripped versie ernaast hadden. In het echt moet je die ene functie uit zevenhonderdelf zelf vinden. Dat is het moeilijke werk, en dat hebben we hier overgeslagen.""",
["C: alles vlot; Rust: zoeken levert niets op, pseudocode te lang",
 "C#: metadata, geen gedecompileerde C#",
 "Kanttekening: het adres van de Rust-functie kenden we al",
 "→ Reconstructie en verificatie"], bron='eigen proef, 30/11/2026'))

B.append(slide('rea-reconstructie', 'Reconstructie en verificatie',
    p('"See a feature you like. Understand how it works, down to the binary level."', 36, '#595959')
    + flow(card('Evidence', 'wat doet het origineel?', size=33), card('Obligation ledger', 'wat moet bewezen worden?', size=33),
           card('Eigen code', 'geschreven door de agent', size=33), groen('Verificatie', 'zelfde gedrag op de testgevallen?', size=33))
    + ul(['Een verplichting sluit pas met een **eigenaar**, **testgevallen** én een **geslaagde controle**',
          'Het bewijs moet van **hetzelfde niveau** zijn als de waarneming',
          'Voorbeeld DX-Ball (projectsite): geluidsfunctie vergeleken met **3.205** gevallen van de originele x86-code'], size=35)
    + rood('Let op', '`verify_reconstruction` bewijst enkel de **opgegeven** gevallen, geen algemene gelijkheid. En technisch kunnen is niet hetzelfde als **mogen** (deel 10).', size=33, flex='none'),
"""REA verkoopt zichzelf met de zin: zie een functie die je leuk vindt, en begrijp hoe ze werkt. De agent kan op basis van de Evidence een eigen implementatie schrijven.

Om te vermijden dat dat giswerk wordt, bestaat de obligation ledger: een lijst van alles wat bewezen moet worden. Een verplichting wordt pas afgesloten als er een eigenaar is, testgevallen, en een geslaagde controle. Het bewijs moet bovendien van hetzelfde niveau zijn als de oorspronkelijke waarneming. Een voorbeeld van de projectsite is DX-Ball, een oud spel, waar een geluidsberekening met 3.205 gevallen van de originele code vergeleken werd.

Let op twee dingen. De verificatie bewijst enkel de opgegeven gevallen, net zoals unit tests. En dat iets technisch kan, betekent niet dat het mag.""",
["Evidence → obligation ledger → eigen code → verificatie",
 "Sluit pas met eigenaar, testgevallen en geslaagde controle",
 "DX-Ball: 3.205 gevallen vergeleken",
 "Bewijst enkel opgegeven gevallen; kunnen ≠ mogen",
 "→ Werkt het beter?"], bron='github.com/morluto/rea: README, docs/reference'))

B.append(slide('kb-rea-kritisch', 'Werkt het beter dan een agent zonder REA?',
    row(col(h3('rea-lab: 482 runs', 38),
            ul(['Vijf vooraf geregistreerde studies (Windows, REA 6.4.0, Claude Code)',
                '**Geen enkele** significante winst in slaagkans',
                'Studie 1: 28/30 **met en zonder** REA, maar ± dubbel zo traag',
                'Studie 2: 11/24 zonder, 4/24 met (p = 0,092: niet significant)'], size=31)),
        col(h3('leanrea: 36 runs', 38),
            ul(['Skill van 8 KB + gewone commandoregel: **74/75**, REA 6.5.0: **75/75**',
                '38% minder tijd, 35% minder kost',
                'Beperking: één model, één machine, zonder Ghidra, Hopper of JADX'], size=31)), gap=56)
    + row(groen('Wat dit wel zegt', '**Meer tools is niet vanzelf een beter resultaat.** Gebruik REA voor gerichte vragen.', size=32),
          rood('Wat dit niet zegt', 'Niet dat REA nutteloos is: oudere versies, kleine opgaven, en **controleerbaarheid** werd niet gemeten.', size=32), gap=32, align='stretch'),
"""De vraag die een informaticus moet stellen: werkt het beter dan een agent zonder REA? Er bestaan onafhankelijke metingen, en ze zijn nuchter.

Rea-lab deed vijf vooraf geregistreerde studies met samen 482 runs. In geen enkele werd een significante winst in slaagkans gevonden. In de eerste studie werden 28 van de 30 opgaven opgelost, met en zonder REA, maar met REA duurde het ongeveer dubbel zo lang. In de tweede scoorde de groep zonder REA zelfs hoger, al is dat verschil niet significant.

Leanrea verving de 139 tools door een skill van acht kilobyte met gewone commandoregeltools, en haalde bijna dezelfde score met minder tijd en geld. Wel op één model en één machine, en zonder Ghidra of Hopper in beide groepen. De maker heeft ook belang bij het resultaat.

Wat bewijst dit? Dat meer tools niet vanzelf een beter resultaat geven. Wat bewijst het niet? Dat REA nutteloos is. Het gaat over oudere versies en kleine opgaven, en controleerbaarheid werd niet gemeten.""",
["rea-lab: 482 runs, geen significante winst, ± dubbel zo traag",
 "leanrea: 74/75 tegenover 75/75, 38% minder tijd; kleine meting, belanghebbende maker",
 "Meer tools ≠ beter resultaat; maar controleerbaarheid niet gemeten",
 "Examen: een meting correct interpreteren, met beperkingen",
 "→ Grenzen en risico's"], kern=True, bron='rea-lab en leanrea (GitHub), via awesome-reverse-engineer-anything'))

B.append(slide('rea-risico', 'Grenzen en risico\'s van REA',
    '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px 32px">'
    + rood('Lokaal, maar niet privé', 'Analyse lokaal; de resultaten gaan naar de **modelaanbieder**.', size=33)
    + rood('Dynamische tools voeren echt uit', '`observe_native_calls` start het programma. Geen malware op je eigen toestel.', size=33)
    + rood('Prompt injection', 'Strings in een binary zijn door een vreemde geschreven.', size=33)
    + rood('Namaak', 'Kopieën van een populaire repository. Enkel officiële bronnen.', size=33)
    + card('Contextkost', 'Eén aanroep van `binary_session`: **194.894** tekens bij ons.', size=33)
    + card('Beschikbaarheid', 'Hangt af van OS, engine, bestand en **licentie** (IDA, Hopper, JEB).', size=33)
    + '</div>' + spacer()
    + p('**Disclaimer** van het project: geen steun voor DRM-omzeiling, cheats of het kopiëren van beschermde code en assets.', 34, '#595959'),
"""De grenzen en risico's. De analyse draait lokaal, maar de resultaten gaan naar je agent, en dus naar de aanbieder van het model. Onderzoek je vertrouwelijke software, dan is dat een probleem.

Dynamische tools voeren het programma echt uit. Doe dat nooit met malware op je eigen toestel. Strings in een binary zijn geschreven door een vreemde. Er kan een instructie voor je agent in staan: dat is prompt injection. En door de populariteit bestaan er kopieën van de repository. Denk aan de les over supply chain.

Er zijn ook praktische grenzen. Eén aanroep van binary_session gaf bij ons bijna 195.000 tekens terug. Dat kost context en dus geld. En de beschikbaarheid hangt af van je systeem, je decompiler en je licenties. Het project zegt uitdrukkelijk dat het DRM-omzeiling, cheats en het kopiëren van beschermde code niet steunt.""",
["Lokaal ≠ privé; dynamisch = echt uitvoeren",
 "Prompt injection via strings; namaakrepository's",
 "Contextkost: 194.894 tekens voor één aanroep",
 "Disclaimer: geen DRM, cheats, kopiëren",
 "→ Trend 2: AI-agents in het algemeen"], bron='REA README en DISCLAIMER; eigen proef'))

# ------------ AI ------------
B.append(divider('div-ai', 'Trend 2', 'AI-agents als reverse engineers', 'Hoe goed zijn ze echt?',
"""REA is één voorbeeld van een bredere beweging. Agents sturen decompilers aan via MCP: voor IDA, voor Ghidra, voor radare2. Een taalmodel is goed in wat een klassieke decompiler niet kan: betekenis geven. Maar hoe goed zijn ze echt?""",
["Agents sturen decompilers aan via MCP (ida-pro-mcp, GhidraMCP, REA)", "Sterk in betekenis geven", "→ Mens tegen machine"]))

B.append(slide('mens-machine', 'Mens tegen machine',
    tabel(['', 'Beste mensen (top 10 van 48)', 'Sterkste agents'],
          [['Score opgave 1 (op 7)', '6,7', '6,6 tot 6,8'],
           ['Score opgave 2 (op 7)', '5,5', '6,0 tot 6,2'],
           ['Tijd opgave 1', '4.498 s', '**628 s** (geslaagde agents)'],
           ['Tijd opgave 2', '2.797 s', '**666 s** (geslaagde agents)'],
           ['Revisit rate, opgave 1', '**86%**', '8%']], [32, 34, 34], 34)
    + ul(['**Humans vs. Machines** (okt. 2026): 9 modellen; enkel de **drie sterkste** halen dit, zwakke scoren 0 tot 3',
          '*Greedy fetching*: agents **verzamelen**, mensen **herlezen**',
          'Beperking: twee kleine statische opgaven, geen debugger, mogelijk in de trainingsdata'], size=34),
"""Een studie van oktober 2026 liet negen modellen dezelfde opgaven oplossen als menselijke analisten. De sterkste drie, GPT-5.5 Pro, Claude Opus 4.8 en Kimi K3, scoren op beide opgaven niet slechter dan de tien beste mensen van de 48. En ze zijn veel sneller: ongeveer tien minuten tegenover meer dan een uur voor de eerste opgave.

Zwakkere modellen halen dat niveau helemaal niet. Sommige scoren nul.

Het interessantste is hoe ze werken. Op de eerste opgave hadden mensen een revisit rate van 86 procent: ze keren voortdurend terug naar code die ze al zagen. Bij agents was dat 8 procent. Ze verzamelen gretig nieuwe code, maar herlezen zelden. De auteurs noemen dat greedy fetching.

Vergeet de beperkingen niet. Twee kleine opgaven, zonder debugger, en misschien stonden ze in de trainingsdata.""",
["Drie sterkste modellen niet slechter dan top 10 van 48 mensen; veel sneller",
 "Zwakke modellen: 0 tot 3",
 "Greedy fetching: 8% tegenover 86% herlezen",
 "Beperkingen: twee kleine opgaven, geen debugger",
 "→ Waar falen agents?"], bron='arXiv 2610.14960 (10/2026)'))

B.append(slide('kb-ai-grenzen', 'Begrijpen lukt vaker dan correct doen',
    row(groot_getal('88%', 'van 100 echte lekken **gevonden** door de beste agent'),
        groot_getal('20%', 'omgezet in een **werkende exploit**'),
        groot_getal('10 → 25%', 'exploits op 20 taken, als de agent ook de **patch** krijgt', size=96), gap=48)
    + row(col(h3('Waar agents falen', 36),
              ul(['**Hallucinaties**: een plausibele naam is geen juiste naam', '**Decompilerfouten erven** (denk aan 4.028 regels)',
                  '**Omvang**: 1,9 tot 39,1% van de programma\'s past niet in 1 miljoen tokens', '**Dynamisch gedrag** en **prompt injection**'], size=31)),
          col(h3('Wat telt', 36),
              ul(['**Reveree**: het model bepaalt het meest, prompting weinig; fouten zitten bij het **begrijpen**',
                  '**BinDeObfBench**: redeneervermogen telt meer dan modelgrootte; redeneermodellen blijven robuust bij obfuscation'], size=31)), gap=48),
"""CyberBinGym, een benchmark van november 2026, gaf agents honderd echte lekken in stripped binaries, zonder broncode. De beste agent vindt het lek in 88 procent van de gevallen. Maar een werkende exploit maken lukt maar in 20 procent. Begrijpen lukt veel vaker dan correct uitvoeren. Dat zagen we ook bij de reconstructie van broncode.

Het derde cijfer is het belangrijkste voor jullie. Krijgt de agent ook de gerepareerde versie, dan stijgt het aantal exploits op twintig taken van 10 naar 25 procent. Een patch is dus een aanwijzing. Dat heet patch diffing, en het betekent dat je updates sneller moet uitrollen dan vroeger.

Waar falen agents? Ze hallucineren namen, ze erven fouten van de decompiler, grote programma's passen niet in hun context, en tekst in de binary kan hen misleiden. Nakijken blijft mensenwerk.""",
["CyberBinGym: 88% gevonden, 20% exploit; met patch 10 → 25%",
 "Patch diffing → updates sneller uitrollen",
 "Falen: hallucinaties, geërfde fouten, omvang, dynamisch gedrag, prompt injection",
 "Examen: waarom begrijpen ≠ correct uitvoeren; patch diffing",
 "→ Case: een N64-game decompileren met agents"], kern=True, bron='arXiv 2611.10723; 2610.14960; 2609.01185; 2604.08083'))

B.append(slide('goedkoop', 'Wat verandert er als het goedkoop wordt?',
    row(card('Beveiliging', '"Te duur om te kraken" houdt minder lang stand. Elke patch verraadt sneller het lek.', size=37),
        card('Licenties: chardet', 'Maart 2026: LGPL-bibliotheek met AI herschreven, als MIT uitgebracht (later 0BSD). De oorspronkelijke auteur protesteert.', size=37),
        card('Recht', 'Veel regels staan reverse engineering toe **omdat het moeilijk is**. Valt die drempel weg, dan staan ze onder druk.', size=37), gap=32, align='stretch')
    + spacer()
    + p('**Clean room**: team A beschrijft het gedrag, team B bouwt enkel met die beschrijving.', 38)
    + p('Bij een AI-agent: wie bewijst dat het model de originele code **nooit zag**?', 38, ROOD)
    + spacer(),
"""Wat verandert er als reverse engineering goedkoop wordt? Drie dingen. Voor beveiliging geldt dat het argument te duur om te kraken minder lang standhoudt.

Voor licenties is chardet het voorbeeld van het jaar. Een Python-bibliotheek onder LGPL werd in maart 2026 door de beheerder met AI volledig herschreven en als MIT uitgebracht. De oorspronkelijke auteur protesteerde: dit was geen clean room, dus je mag de licentie niet wijzigen. De licentie veranderde later nog naar 0BSD. In de bronnen die we raadpleegden vonden we geen gerechtelijke uitspraak.

Clean room betekent dat één team het gedrag beschrijft en een ander team bouwt, zonder ooit de code te zien. Bij een AI-model is dat moeilijk te bewijzen, want de code zat misschien in de trainingsdata.

En het recht zelf staat onder druk. Een juridisch artikel van oktober 2026 stelt dat veel regels reverse engineering toestaan omdat het moeilijk is. Die aanname verdwijnt.

Over die clean room gaat de derde trend.""",
["Beveiliging: 'te duur' houdt minder stand",
 "chardet (maart 2026): LGPL → AI-herschrijving → MIT → 0BSD; betwist",
 "Clean room is moeilijk te bewijzen met een model",
 "Recht steunt op moeilijkheid als filter",
 "→ Trend 3: black-box reverse engineering met AI"], bron='H. Meeker (09/04/2026); arXiv 2610.35633 (10/2026)'))

# ------------ recht ------------
B.append(slide('kb-recht', 'Wat mag? De Europese Softwarerichtlijn (2009/24/EG)',
    tabel(['Wat?', 'Mag het?', 'Waar'],
          [['Observeren, bestuderen, testen bij normaal gebruik', '**Ja**; een contract kan het niet verbieden', 'art. 5(3), 8'],
           ['Fouten herstellen, ook door te decompileren', '**Ja** voor de rechtmatige verkrijger, voor zover nodig en binnen het contract', 'art. 5(1); *Top System* (HvJ, 2021)'],
           ['Decompileren voor interoperabiliteit', '**Ja, strikt**: onmisbaar, recht op gebruik, info niet al beschikbaar, enkel nodige delen', 'art. 6, 8'],
           ['Resultaat gebruiken voor een in wezen gelijkaardig programma', '**Nee**', 'art. 6(2)']], [36, 42, 22], 32)
    + ul(['Apart geregeld: **DRM**, **bedrijfsgeheimen**, **octrooien**, inbreken in **andermans systeem**',
          'Auteursrecht beschermt de **code**, niet het **idee**'], size=33)
    + p('Geen juridisch advies. In België omgezet in boek XI van het Wetboek van economisch recht.', 29, '#595959'),
"""Wat mag in Europa? De Softwarerichtlijn uit 2009, in België omgezet in boek elf van het Wetboek van economisch recht.

Observeren, bestuderen en testen terwijl je het programma normaal gebruikt, mag. Een contract kan dat niet verbieden. Fouten herstellen door te decompileren mag voor wie het programma rechtmatig verkreeg, voor zover nodig en binnen de contractvoorwaarden. Dat besliste het Hof van Justitie in 2021 in een Belgische zaak, Top System tegen de Belgische Staat.

Decompileren om een ander programma te laten samenwerken mag ook, maar onder strikte voorwaarden: het moet onmisbaar zijn, je moet het programma mogen gebruiken, de informatie mag niet al beschikbaar zijn, en je beperkt je tot de nodige delen. Wat niet mag, is het resultaat gebruiken voor een programma dat in wezen gelijkaardig is.

DRM, bedrijfsgeheimen, octrooien en inbreken in andermans systeem zijn apart geregeld. Dit is geen juridisch advies: twijfel je, vraag het aan een jurist.""",
["Observeren: ja; fouten herstellen: ja (Top System); interoperabiliteit: strikt; gelijkaardig programma: nee",
 "Contract kan art. 5(3) en 6 niet uitsluiten",
 "DRM, bedrijfsgeheim, octrooi, computercriminaliteit: apart",
 "Examen: de vier gevallen en de voorwaarden van art. 6",
 "→ Case: dezelfde daad in de VS"], kern=True, bron='Richtlijn 2009/24/EG; HvJ C-13/20 (06/10/2021)'))

B.append(slide('ethiek', 'Vijf vragen voor je begint',
    ul(['Heb ik het **recht** om dit bestand te onderzoeken?',
        'Wat is mijn **doel**, en heb ik hier reverse engineering voor nodig?',
        '**Waar** doe ik het? Malware: enkel in een geïsoleerde VM',
        'Wat doe ik met wat ik vind? Een lek: **gecoördineerd melden** (in België: het CCB)',
        '**Wie** krijgt mijn gegevens te zien, ook de AI-aanbieder?'], size=40, ordered=True)
    + spacer()
    + groen('Het beste legale oefenterrein', '**Je eigen build.** Onderzoek hem zoals een aanvaller dat zou doen, vóór de aanvaller het doet. Daarna: CTF\'s en crackmes.', size=38, flex='none'),
"""Vijf vragen voor je begint. Heb ik het recht om dit te onderzoeken? Wat is mijn doel, en is er geen eenvoudiger weg, zoals de documentatie? Waar doe ik het, zeker bij malware? Wat doe ik met wat ik vind? Een lek meld je gecoördineerd; in België is het Centrum voor Cybersecurity België het aanspreekpunt. En wie krijgt mijn gegevens te zien? Vergeet de AI-aanbieder niet.

Wil je oefenen, dan is het beste legale oefenterrein je eigen build. Neem een project dat je zelf maakte, bouw een release en kijk wat je terugvindt: namen, paden, sleutels. Je zal verrast zijn. Daarna zijn er CTF's en crackmes: programma's die gemaakt zijn om te kraken.""",
["Recht, doel, plaats, melden, gegevens",
 "Lek: gecoördineerd melden, CCB",
 "Oefen op je eigen build; daarna CTF's en crackmes",
 "→ Wat neem je mee als ontwikkelaar?"]))

B.append(slide('ontwikkelaar', 'Wat neem je mee als ontwikkelaar?',
    ul(['Alles wat je **levert**, kan gelezen worden',
        '**Geen geheimen** in de client; **beslissingen** op de server',
        '**Strip** release-builds en lever geen source maps mee',
        'Obfuscation is een **laagje**, geen muur',
        '**Installeer updates snel**: patches verraden lekken',
        '**Controleer** wat een tool of agent beweert: terug naar de assembly, of meten'], size=40)
    + code('''
[profile.release]
strip = "symbols"          # namen weg: hygiëne
lto = "fat"                # optimalisatie, geen beveiliging
panic = "abort"            # verandert gedrag bij een panic''', 'bash', 27),
"""Wat neem je mee als ontwikkelaar? Ga ervan uit dat alles wat je levert, gelezen kan worden. Zet dus geen geheimen in de client en neem beslissingen op de server. Strip je builds, zie obfuscation als een laagje, installeer updates snel, en controleer wat een tool of agent beweert.

Onderaan een stukje configuratie voor Rust. Dit is geen Rust-code maar TOML, en het hoort in het bestand Cargo.toml van je project. We lopen de vier regels af.

profile.release tussen rechte haken: deze instellingen gelden enkel als je bouwt met cargo build --release. Je gewone debug-build verandert niet, en dat wil je ook, want daar heb je de namen nodig.

strip is symbols: de linker verwijdert de symbolen en debuginformatie. Functienamen zoals bereken_korting verdwijnen. Bij ons zakte het aantal regels van nm van 881 naar 72. Panic-paden blijven staan, want dat zijn gewone strings, en op macOS bleven ook namen uit de standaardbibliotheek achter. Goede hygiëne, geen volledige schoonmaak.

lto is fat: link-time optimization. Normaal optimaliseert de compiler elke crate grotendeels apart. Met fat bekijkt hij alles samen, kan hij meer inlinen en meer ongebruikte code weggooien. Je build duurt langer, je programma wordt vaak kleiner. Het is geen beveiliging: dit was de build waarin de geheime code opnieuw zichtbaar werd.

panic is abort: standaard wordt bij een panic de stack netjes afgebouwd en lopen alle destructors. Met abort stopt het programma meteen. Dat scheelt code, maar het verandert het gedrag: destructors lopen dan niet, en catch_unwind vangt niets meer op. Zet dat dus niet blind aan, zeker niet op een server.

Wil je ook de bestandspaden aanpakken, gebruik dan de compileroptie remap-path-prefix. Laat studenten dit zelf proberen: bouw een eigen project met en zonder profiel, en vergelijk met nm en strings.""",
["TOML in Cargo.toml; [profile.release] geldt enkel voor cargo build --release",
 "strip: nm ging van 881 naar 72 regels; panic-paden blijven",
 "lto: alles samen optimaliseren; hier kwam de string terug",
 "panic=abort: destructors lopen niet, catch_unwind vangt niets",
 "Oefening: eigen project bouwen met en zonder profiel, vergelijken met nm en strings",
 "→ Begrippenlijst"]))

B.append(slide('begrippen-1', 'Begrippenlijst (1/2): basis',
    grid2(['**Reverse engineering**: een afgewerkt product onderzoeken om te begrijpen hoe het werkt',
           '**Disassembler**: machinecode → assembly',
           '**Decompiler**: reconstrueert hogere code (pseudocode)',
           '**Static / dynamic analysis**: zonder / met uitvoering',
           '**Symbool**: naam van een functie of variabele in een binary',
           '**Strippen**: symbolen en debuginfo verwijderen',
           '**Cross-reference**: plaats die naar een adres, functie of string verwijst',
           '**Control-flow graph**: graaf van codebasic blocks en jumps',
           '**Ownership / borrowing**: één eigenaar / veel lezers of één schrijver',
           '**Lifetime**: hoe lang een reference geldig is; enkel bij compileren',
           '**Monomorphization**: per type een kopie van generieke code',
           '**Discriminant / niche**: hoe een enum zijn variant aangeeft',
           '**Inlining**: functie-inhoud op de plaats van de aanroep',
           '**Metadata**: namen en types die het platform bewaart'], size=28),
"""De eerste helft van de begrippenlijst: de basis uit deel één tot vier. Je moet elk begrip kunnen definiëren en met een voorbeeld uitleggen. Let op de paren: disassembler en decompiler, statisch en dynamisch, ownership en borrowing. De volledige lijst staat in de cursustekst.""",
["Basisbegrippen deel 1–4",
 "Paren: disassembler/decompiler, statisch/dynamisch, ownership/borrowing",
 "Examen: definitie + voorbeeld"]))

B.append(slide('begrippen-2', 'Begrippenlijst (2/2): bescherming, REA en black-box',
    grid2(['**Obfuscation**: moeilijk leesbaar maken met behoud van gedrag',
           '**Control-flow flattening**: structuur verbergen in één state machine',
           '**Opaque predicate**: vaste uitkomst, moeilijk te bewijzen',
           '**Packer**: verpakt code gecomprimeerd of versleuteld',
           '**Virtualization**: code → eigen, onbekende bytecode',
           '**White-box / man-at-the-end**: aanvaller bezit het toestel',
           '**Virtual black-box**: ideaal van perfecte obfuscation; algemeen onmogelijk',
           '**Patch diffing**: versies vergelijken om een reparatie te vinden',
           '**REA**: orchestration layer die RE-tools aan AI-agents geeft',
           '**Skill**: instructies (Markdown) voor een agent',
           '**MCP**: protocol waarmee een agent tools ontdekt en aanroept',
           '**Provider**: engine die decompileert (Hopper, Ghidra, IDA, Kuna)',
           '**Evidence**: resultaat met hash, herkomst, zekerheid, beperkingen',
           '**Black-box RE**: enkel gedrag observeren, niet in de code kijken',
           '**Oracle / differential testing**: origineel en nabouw vergelijken',
           '**Clean room**: team A specificeert, team B bouwt zonder het origineel te zien'], size=27),
"""De tweede helft: bescherming, REA en black-box. Let vooral op het verschil tussen skill, MCP en provider. De skill geeft instructies, MCP is de verbinding, de provider decompileert. Onthoud bij Evidence: controleerbaar is niet hetzelfde als juist. En bij clean room: het is een proces dat je moet kunnen aantonen, met twee gescheiden teams.""",
["Bescherming: obfuscation, flattening, virtualization, white-box",
 "REA: skill, MCP, provider, Evidence uit elkaar houden",
 "Black-box, oracle, clean room (twee teams)",
 "Examen: definitie + voorbeeld"]))

B.append(slide('conclusie', 'Conclusie',
    ul(['**Compileren gooit informatie weg**; een decompiler reconstrueert en kan zich vergissen',
        '**Metadata bepaalt de moeilijkheid**: bytecode bijna open, stripped Rust zwaar',
        '**Rust verbergt veel** door omvang en optimalisatie, maar niet de logica',
        '**Bescherming koopt tijd**; enkel wat je niet levert, is veilig',
        '**Perfecte obfuscation bestaat niet** in het algemeen: de processor moet kunnen lezen',
        '**REA** verbindt agents met bestaande tools en maakt resultaten controleerbaar, niet vanzelf juist',
        '**AI verlaagt de kost**: beveiliging en recht verschuiven mee',
        '**Black-box en clean room**: nabouwen zonder te kijken mag, maar je moet het kunnen **aantonen**'], size=36, ordered=True)
    + spacer()
    + p('Vraag bij elke bewering: **wie zegt dit, over welk bestand, en hoe controleer ik het?**', 40, '#595959'),
"""De conclusie in acht punten. Compileren gooit informatie weg, en een decompiler reconstrueert met vallen en opstaan. Metadata bepaalt de moeilijkheid. Rust verbergt veel door omvang en optimalisatie, maar niet de logica. Bescherming koopt tijd, en enkel wat je niet levert is veilig. Perfecte obfuscation bestaat niet in het algemeen. REA verbindt agents met bestaande tools en maakt resultaten controleerbaar, maar niet vanzelf juist. AI verlaagt de kost, waardoor beveiliging en recht mee verschuiven. En met black-box en clean room kan je een programma nabouwen zonder erin te kijken, zoals PhotoCraft, maar het proces moet je kunnen aantonen.

Onthoud bij elke bewering, van een tool, van een agent of van deze les, drie vragen. Wie zegt dit? Over welk bestand? En hoe controleer ik het?""",
["Acht punten: verlies, metadata, Rust, tijd kopen, geen perfectie, REA, AI, black-box/clean room",
 "Drie vragen: wie zegt dit, over welk bestand, hoe controleer ik het?"]))

B.append(slide('vragen', 'Vragen?',
    p('Discussie: als een AI-agent in een namiddag kan achterhalen hoe een functie van je concurrent werkt, **mag** je die dan nabouwen? En wat doe je met die van **jou**?', 40)
    + p('Belangrijkste bronnen', 38, bold=True)
    + ul(['Eigen proef (30/11/2026): `bron/voorbeelden/`, REA 6.3.0 met Hopper',
          'github.com/morluto/rea (docs, commit 6af7a04); skill `reverse-engineer-anything`; rea-lab; leanrea',
          'Microsoft RIFT (2025); *Decompiling Rust* (arXiv 2507.18792); Hex-Rays IDA 9.5',
          'Barak e.a. (2001); Jain, Lin, Sahai (2020); Pushan (arXiv 2603.18355)',
          '*Humans vs. Machines* (2610.14960); Reveree (2609.01185); SoK (2610.11556); CyberBinGym (2611.10723)',
          'Richtlijn 2009/24/EG; HvJ C-13/20 *Top System*; *Cheap Reverse Engineering* (2610.35633)'], size=30),
"""Dan is er tijd voor vragen. Een discussievraag om te beginnen. Stel dat een AI-agent in een namiddag kan achterhalen hoe een functie van je concurrent werkt. Mag je die dan nabouwen? Denk aan het verschil tussen idee en uitdrukking, aan artikel zes, en aan de clean room. En draai het dan om: wat doe je met de functies van jouw eigen product?

De volledige bronnenlijst staat in de cursustekst.""",
["Discussie: nabouwen met AI, mag dat? En jouw product?",
 "Denk aan idee versus uitdrukking, art. 6, clean room",
 "Volledige bronnenlijst in de cursustekst"]))
