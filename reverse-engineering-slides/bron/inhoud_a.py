"""Slides deel A: intro, Rust, wat is reverse engineering, waarom is het moeilijk.

Vereenvoudigde versie (december 2026) voor derdejaarsstudenten zonder voorkennis van native code of RE-tools.
De uitgebreide versie (108 slides) staat in de git-geschiedenis (commit f6e9044).
"""
from helpers import *

A = []

A.append(cover(
"""Welkom. Vandaag gaat het over reverse engineering. Dat betekent: een afgewerkt programma onderzoeken om te begrijpen hoe het werkt, zonder dat je de broncode hebt.

Eerst een geruststelling: je hebt geen voorkennis nodig van assembly, van C of van speciale tools. We blijven bij de ideeën. Die maken we concreet met verhalen uit de praktijk: games die fans opnieuw opbouwden, kopieerbeveiliging en cheats, een gelekte GTA VI, en een Photoshop-kloon die door AI-agents geschreven werd.

Door de hele les loopt één rode draad. Compileren gooit veel informatie weg, maar nooit het gedrag van het programma. Wie genoeg tijd heeft, kan dat gedrag terugvinden. En AI maakt die tijd korter.""",
["Geen voorkennis nodig: ideeën, geen assembly",
 "Verhalen: games, kopieerbeveiliging, GTA VI, PhotoCraft",
 "Rode draad: compileren gooit informatie weg, maar nooit het gedrag",
 "→ Het plan"]))

A.append(slide('agenda', 'Agenda',
    ul(['De basis van Rust',
        'Wat is reverse engineering?',
        'Waarom is het moeilijk, en voor welke talen?',
        'Kan je je software beschermen?',
        'Praktijk: GTA VI op pc?',
        'Gereedschap en praktijk: Adobe-software die blijft leven',
        'Trend 1: AI-agents als reverse engineers',
        'Trend 2: nabouwen zonder te kijken (black-box en clean room)',
        'Wat mag? Recht en ethiek'], size=37)
    + spacer()
    + '<p style="font-size:32px;line-height:1.4;color:#595959">Slides met <span style="color:#C00000">Kernbegrip</span> rechtsboven zijn examenstof. Slides met een blauw label <span style="color:#FFFFFF;background:#1F3864;padding:0 10px;font-weight:700">CASE</span> tonen een begrip in de praktijk: context, geen examenstof.</p>',
"""Zo ziet de les eruit.

We beginnen met de basis van Rust. Dat lijkt misschien een omweg, maar Rust is een van de moeilijkste talen om terug te lezen, en het komt de hele les terug. Daarna bekijken we wat reverse engineering precies is, waarom het zo moeilijk is, en waarom de ene taal veel opener is dan de andere.

Dan de verdediging: kan je je eigen software beschermen? Met GTA VI zien we hoe dat in het echt loopt. Daarna het gereedschap, en wat er gebeurt met software van Adobe wanneer Adobe ermee stopt.

We eindigen met twee trends: AI-agents die zelf reverse engineeren, en programma's nabouwen zonder ooit in de code te kijken. En helemaal op het einde: wat mag er eigenlijk volgens de wet?

Nog iets praktisch over de slides. Staat er rechtsboven in het rood Kernbegrip, dan is dat examenstof. Een blauw label CASE betekent een voorbeeld uit de praktijk. De cijfers daarvan moet je niet kennen, het begrip dat ze tonen wel.""",
["Rust → wat is RE → waarom moeilijk → bescherming",
 "Praktijk: GTA VI, Adobe",
 "Trends: AI-agents, nabouwen zonder te kijken; dan recht",
 "Kernbegrip = examen; CASE = context",
 "→ Het lopende voorbeeld"]))

A.append(slide('voorbeeld', 'Het lopende voorbeeld: een geheime kortingscode',
    row(col(code('''
int bereken_korting(const Klant *klant,
                    const char *code) {
    int korting = 0;
    if (klant->punten > 100)
        korting += 10;
    if (strcmp(code, "AP-2026") == 0)
        korting += 25;
    return korting;
}''', 'c', 30, kopie=voorbeeld('korting.c')), flex='1.2'),
        col(h3('De regels'),
            ul(['Meer dan 100 punten: **10%** korting',
                'Wie de code `AP-2026` kent: **25%** extra'], size=34),
            rood('De vraag van vandaag', 'Iemand heeft **enkel de app**, niet deze broncode. Vindt die de geheime code? En hoe?', size=32)), gap=48)
    + p('Spoiler: ja. De rest van de les gaat over **hoe**, **hoe moeilijk**, en **wat je ertegen kan doen**.', 34, '#595959'),
"""Eerst een klein voorbeeld, want dat komt de hele les terug.

Stel: een webshop-app berekent korting. Heb je meer dan honderd klantenpunten, dan krijg je tien procent. En wie de geheime code AP-2026 kent, krijgt er nog vijfentwintig procent bij.

Je hoeft geen C te kennen om dit te lezen. Lees het gewoon als pseudocode: twee keer een if, en één keer twee teksten vergelijken.

Dan de vraag van vandaag. Iemand heeft enkel de geïnstalleerde app, niet deze broncode. Kan die persoon de geheime code vinden? Wat denken jullie?

(Laat even reageren.)

Het korte antwoord is ja. De rest van de les gaat over hoe dat gaat, waarom het in de ene taal veel moeilijker is dan in de andere, en wat je als ontwikkelaar kan doen. Eén ding verklap ik al: de code beter verstoppen is niet het antwoord.""",
["Twee regels: > 100 punten = 10%; code AP-2026 = 25% extra",
 "Lees het als pseudocode, C kennen is niet nodig",
 "Vraag: wie enkel de app heeft, vindt die de code? Ja",
 "→ Waar kom je dit in het echt tegen?"]))

A.append(slide('case-intro', 'Reverse engineering in het wild',
    p('Geen labo-oefening: dit gebeurt elke dag, in software die je kent.', 36)
    + '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">'
    + card('GTA Online', 'Een speler maakt de laadtijd **70% korter**, zonder broncode. Rockstar betaalt hem.', size=33)
    + card('Super Mario 64', 'Fans schrijven de broncode opnieuw tot ze **byte per byte** dezelfde game opleveren.', size=33)
    + card('GTA VI', 'Twee weken na de release draait een gelekte Xbox-versie **half op pc**. Take-Two haalt 13.900 projecten offline.', size=33)
    + card('Flash', 'Adobe stopte ermee. Vrijwilligers bouwden de speler na in **Rust**.', size=33)
    + card('PhotoCraft', 'AI-agents bouwen **Photoshop** na, zonder in de code van Adobe te kijken.', size=33)
    + card('Denuvo', 'Wat levert drie maanden **kopieerbeveiliging** op? Een econoom rekende het uit.', size=33)
    + '</div>' + spacer()
    + p('Een blauw label **CASE** rechtsboven: zo ziet een begrip eruit in de praktijk.', 32, '#595959'),
"""Voor we de theorie induiken: dit is geen droog onderwerp. Reverse engineering gebeurt elke dag, in software die je kent. Hier zijn zes voorbeelden die later in de les terugkomen.

Een speler ergerde zich aan zes minuten laadtijd in GTA Online, vond de oorzaak zonder broncode, en kreeg tienduizend dollar van Rockstar. Fans schreven de broncode van Super Mario 64 opnieuw, zo precies dat er exact dezelfde game uitkomt. Van GTA VI lekte een Xbox-versie, en binnen twee weken draaide die half op pc. Flash werd opgegeven door Adobe, en vrijwilligers bouwden het na. PhotoCraft is een Photoshop-kloon, geschreven door AI-agents. En een econoom rekende uit wat kopieerbeveiliging in games echt oplevert.

Bij elk van die verhalen zie je rechtsboven het blauwe label CASE.""",
["GTA Online, Mario 64, GTA VI, Flash, PhotoCraft, Denuvo",
 "Blauw CASE-label = voorbeeld bij een begrip",
 "→ Eerst: de basis van Rust"]))

# ------------ deel 1: Rust ------------
A.append(divider('div-rust', 'Deel 1', 'De basis van Rust', 'Waarom begint een les over reverse engineering met Rust?',
"""Dan het eerste deel: de basis van Rust.

Waarom Rust, in een les over reverse engineering? Om twee redenen. Ten eerste is Rust een van de populairste nieuwe talen voor systeemsoftware. Windows, Linux, Android en de grote browsers gebruiken het al. Ten tweede is een gecompileerd Rust-programma een van de moeilijkste dingen om terug te lezen. Als we begrijpen waarom, begrijpen we meteen veel over reverse engineering.

We blijven bij de ideeën: wat Rust belooft, twee kernbegrippen, en wat de compiler met je code doet.""",
["Rust: populair voor systeemsoftware (Windows, Linux, Android, browsers)",
 "Gecompileerde Rust is moeilijk terug te lezen: waarom?",
 "→ Wat is Rust?"]))

A.append(slide('kb-rust', 'Wat is Rust?',
    p('**Rust** is een gecompileerde taal die **geheugenveilig** is **zonder garbage collector**.', 38)
    + tabel(['', 'C / C++', 'Java / C#', 'Rust'],
            [['Wie ruimt geheugen op?', 'De programmeur', 'Garbage collector, tijdens het draaien', 'De **compiler** voegt het opruimen toe'],
             ['Fout met geheugen', 'Compileert gewoon, crasht of lekt later', 'Voorkomen door de runtime', '**Compileert niet**'],
             ['Wat lever je aan de gebruiker?', 'Machinecode', 'Bytecode, **met namen en types**', 'Machinecode']], [24, 22, 28, 26], 32)
    + rood('Onthoud de laatste rij', 'Wat je levert, bepaalt straks hoe makkelijk iemand je programma kan teruglezen.', size=32, flex='none'),
"""Rust is een gecompileerde taal, net als C en C++. Het grote verschil zit in één belofte: Rust is geheugenveilig, zonder garbage collector.

Wat betekent dat? Kijk naar de tabel. In C beheer je het geheugen zelf. Vergeet je het vrij te geven, dan lekt je programma geheugen. Gebruik je het nog nadat je het vrijgegeven hebt, dan heb je een beveiligingslek. Zulke geheugenfouten zijn de oorzaak van een groot deel van alle lekken in Windows en Chrome.

Java en C# lossen dat op met een garbage collector: een stuk software dat tijdens het draaien opruimt wat niet meer gebruikt wordt.

Rust kiest een derde weg. De compiler controleert vooraf wie eigenaar is van welk stuk geheugen, en voegt zelf de code toe om het op te ruimen. Gebruik je geheugen fout, dan compileert je programma gewoon niet.

Voor deze les is de laatste rij het belangrijkst. Java en C# leveren bytecode, en daarin staan de namen en types nog. C en Rust leveren machinecode: enkel instructies voor de processor. Onthoud dat goed. Het bepaalt straks hoe makkelijk iemand je programma kan teruglezen.""",
["Gecompileerd, geheugenveilig, geen garbage collector",
 "C: zelf opruimen; Java/C#: garbage collector; Rust: de compiler",
 "Fout geheugengebruik compileert in Rust niet",
 "Java/C# leveren bytecode met namen; C/Rust machinecode",
 "Examen: de drie manieren van geheugenbeheer vergelijken",
 "→ Ownership"], kern=True, bron='doc.rust-lang.org/book'))

A.append(slide('kb-ownership', 'Ownership en borrowing',
    row(col(h3('Ownership: één eigenaar'),
            code('''fn main() {
    let a = String::from("Noor");
    let b = a;        // b is nu eigenaar
    println!("{a}");  // compile error E0382
}''', 'rust', 28),
            ul(['Elke waarde heeft **precies één eigenaar**', 'Eigenaar weg = waarde opgeruimd'], size=32)),
        col(h3('Borrowing: lenen'),
            code('''fn main() {
    let mut c = String::from("Noor");
    let lees = &c;         // lezen
    println!("{lees}");
    let schrijf = &mut c;  // schrijven
    schrijf.push('!');
}''', 'rust', 28),
            ul(['**Veel lezers** of **één schrijver**, nooit samen', 'De compiler controleert dat'], size=32)), gap=56)
    + rood('Wat blijft er over in het programma?', '**Niets.** De controles gebeuren enkel bij het compileren. In de machinecode is lenen gewoon een adres.', size=32, flex='none'),
"""Het hart van Rust bestaat uit twee regels.

Links zie je de eerste: ownership. Elke waarde heeft precies één eigenaar. Op regel drie geven we de tekst Noor door van a aan b. In Java zouden a en b daarna allebei naar hetzelfde object wijzen. In Rust verhuist het eigendom: b is nu de eigenaar, en a is ongeldig. Wie a toch nog gebruikt, krijgt een compileerfout.

Waarom zo streng? Als a en b allebei eigenaar waren, zouden ze op het einde allebei dezelfde tekst opruimen. In C is dat een klassiek beveiligingslek.

Rechts de tweede regel: borrowing, of lenen. Je kan een waarde uitlenen om te lezen, met een ampersand, of om te schrijven, met ampersand mut. De regel is: veel lezers tegelijk, of één schrijver, maar nooit allebei. Denk aan een gedeeld document. Iedereen mag tegelijk lezen, maar wie schrijft, doet dat alleen.

En nu het belangrijkste voor deze les. Wat blijft daarvan over in het gecompileerde programma? Niets. Al die controles zijn bewijzen voor de compiler, en daarna verdwijnen ze. Wie het programma later terugleest, ziet geen eigenaars en geen leningen meer. Enkel adressen in het geheugen.""",
["Ownership: precies één eigenaar; doorgeven = verhuizen; a gebruiken → compileerfout",
 "Waarom: anders ruimen twee eigenaars hetzelfde op (lek in C)",
 "Borrowing: veel lezers of één schrijver",
 "In de machinecode: niets van over",
 "Examen: ownership en borrowing uitleggen, en wat ervan overblijft",
 "→ Option en Result"], kern=True))

A.append(slide('kb-option', 'Geen null: Option en Result',
    row(col(code('''fn deel(a: i32, b: i32) -> Result<i32, String> {
    if b == 0 {
        return Err("delen door nul".to_string());
    }
    Ok(a / b)
}

fn main() {
    let punten = vec![150, 80];
    match punten.get(5) {            // Option
        Some(p) => println!("gevonden: {p}"),
        None => println!("geen zesde klant"),
    }
    match deel(10, 0) {              // Result
        Ok(r) => println!("{r}"),
        Err(e) => println!("fout: {e}"),
    }
}''', 'rust', 25), flex='1.3'),
        col(card('Option', '**Misschien** een waarde: `Some(waarde)` of `None`. Vervangt `null`.', size=32),
            card('Result', 'Gelukt of mislukt: `Ok(resultaat)` of `Err(fout)`. Vervangt exceptions voor gewone fouten.', size=32),
            rood('De compiler dwingt je', 'Je **moet** beide gevallen behandelen. Een vergeten `null` bestaat niet.', size=32)), gap=40),
"""Een tweede idee uit Rust: er bestaat geen null.

Wil een functie zeggen dat er misschien geen waarde is, dan geeft ze een Option terug. Dat is ofwel Some, met een waarde erin, ofwel None. In het voorbeeld vragen we het zesde element van een lijst met maar twee elementen. Dat geeft None, en het programma drukt af: geen zesde klant.

Kan een functie mislukken, dan geeft ze een Result terug: Ok met het resultaat, of Err met een foutmelding. Delen door nul geeft hier dus Err.

Met match behandel je elk geval apart, en de compiler controleert dat je er geen vergeet. De beruchte null pointer exception uit Java kan zo gewoon niet voorkomen.

En voor reverse engineering? Ook deze types verdwijnen bij het compileren. Wat overblijft, zijn getallen in het geheugen. Wie het programma terugleest, moet zelf herkennen dat die getallen ooit een Option of een Result waren.""",
["Option: Some(waarde) of None, vervangt null",
 "Result: Ok(resultaat) of Err(fout), vervangt exceptions",
 "match: de compiler dwingt je elk geval te behandelen",
 "Ook deze types verdwijnen bij het compileren",
 "Examen: Option en Result uitleggen",
 "→ Wat doet de compiler met je code?"], kern=True))

A.append(slide('kb-compiler', 'Wat doet de compiler met je code?',
    flow(card('Jouw Rust-code', 'Namen, types, ownership', size=29),
         card('Controleren', 'Types en ownership kloppen?', size=29),
         card('Optimaliseren', 'Sneller en kleiner herschrijven', size=29),
         card('Machinecode', 'Enkel instructies en getallen', size=29))
    + h3('Drie dingen gebeuren onderweg', 36)
    + row(card('Kopiëren', '**Generics**: één functie voor elk type wordt een **aparte kopie** per type. Eén koekjesvorm, veel koekjes.', size=30),
          card('Verdwijnen', '**Inlining**: een kleine functie wordt **ingevuld** waar ze gebruikt wordt. De functie zelf bestaat niet meer.', size=30),
          card('Toevoegen', '**Panics**: de compiler voegt **controles** toe die je nooit schreef, zoals "valt deze index binnen de lijst?"', size=30), gap=28, align='stretch')
    + rood('Gevolg', 'Wat in de binary zit, lijkt **niet** op wat je schreef: meer code, andere vorm, geen namen van types.', size=31, flex='none'),
"""Wat doet de compiler eigenlijk met je code? Hij vertaalt in stappen, zoals je bovenaan ziet. Eerst controleert hij of alles klopt: de types en de regels van ownership. Dan optimaliseert hij: hij herschrijft je code zodat ze sneller en kleiner wordt. Op het einde blijft machinecode over: instructies en getallen voor één soort processor.

Onderweg gebeuren drie dingen die het terugvinden van je code moeilijk maken.

Het eerste is kopiëren. Stel dat je een generieke functie grootste schrijft, die werkt voor gehele getallen, kommagetallen en letters. Dan maakt de compiler voor elk type een aparte kopie. Eén koekjesvorm, veel koekjes. Wie het programma terugleest, ziet dus drie functies in plaats van één.

Het tweede is verdwijnen. Een kleine functie wordt rechtstreeks ingevuld op de plaats waar je ze oproept. Dat heet inlining. Het programma wordt er sneller van, maar de functie zelf bestaat daarna niet meer.

Het derde is toevoegen. Rust controleert bijvoorbeeld bij elke toegang tot een lijst of de index er wel binnen valt. Die controles staan niet in jouw broncode: de compiler voegt ze toe. Loopt het fout, dan stopt het programma met een panic.

Het gevolg: wat in het gecompileerde bestand zit, lijkt niet meer op wat je geschreven hebt.""",
["Controleren → optimaliseren → machinecode",
 "Kopiëren: generics, een kopie per type",
 "Verdwijnen: inlining, kleine functie ingevuld",
 "Toevoegen: panic-controles die je niet schreef",
 "Gevolg: de binary lijkt niet op je broncode",
 "Examen: generics, inlining, panic in eigen woorden",
 "→ En de namen?"], kern=True))

A.append(slide('kb-strip', 'Namen eruit: strip',
    row(col(card('Wat is een symbool?', 'Een **naamkaartje**: "hier begint de functie `bereken_korting`". De processor heeft het **niet nodig**, een mens wel.', size=32),
            card('Wat doet strip?', 'Haalt alle naamkaartjes weg. Vergelijk: de naambordjes van de deuren halen. De kamers blijven.', size=32)),
        col(tabel(['Ons Rust-voorbeeld', 'Met namen', 'Gestript'],
                  [['`bereken_korting` te vinden?', '**ja**', '**nee**'],
                   ['Aantal symbolen', '881', '72'],
                   ['Machinecode (bytes)', '221.436', '**221.436**']], [50, 25, 25], 32),
            rood('Strip verandert geen enkele instructie', 'Het programma doet **exact** hetzelfde. Enkel de namen zijn weg.', size=32)), gap=44)
    + p('Rust stript standaard **niet**: zet zelf `strip = "symbols"` in `Cargo.toml`.', 33, ROOD),
"""En dan de namen. Een programma bevat vaak nog symbolen. Zie een symbool als een naamkaartje: hier begint de functie bereken_korting. De processor heeft die kaartjes niet nodig, want die springt gewoon naar een adres. Maar voor een debugger, voor een crashrapport en voor een reverse engineer zijn ze goud waard. Met de namen weet je meteen waar bereken_korting staat.

Het commando strip haalt al die naamkaartjes weg. Vergelijk het met de naambordjes van alle deuren in een gebouw halen. De kamers blijven precies hetzelfde, maar je moet zelf uitzoeken wat waar is.

Rechts zie je wat dat deed in ons eigen Rust-voorbeeld. Het aantal symbolen ging van 881 naar 72, en bereken_korting was niet meer te vinden. Maar de machinecode bleef tot op de byte hetzelfde. Strip verandert dus niets aan wat het programma doet. Het maakt het enkel moeilijker om te lezen.

Een praktische tip: Rust stript standaard niet, ook niet bij een release-build. Dat moet je zelf aanzetten in Cargo.toml.""",
["Symbool = naamkaartje bij een adres; processor heeft het niet nodig",
 "Strip = naamkaartjes weg; de code blijft identiek",
 "881 → 72 symbolen; machinecode tot op de byte gelijk",
 "Rust stript standaard niet",
 "Examen: wat verwijdert strip wel en niet?",
 "→ Case: wat als je één bestand vergeet?"], kern=True, bron='eigen proef, 30/11/2026 (macOS, rustc 1.99.1); bron/voorbeelden'))

A.append(slide('case-diablo', 'Strip vergeten: hoe Diablo terugkwam',
    tijdlijn([('1996', 'Blizzard brengt **Diablo** uit voor Windows'),
              ('1998', 'De Japanse **PlayStation**-versie bevat per ongeluk een bestand met **alle namen**'),
              ('2018', '**Devilution**: broncode die exact de originele Diablo oplevert'),
              ('2025', '**DevilutionX**: Diablo draait op Linux, macOS en consoles')], size=28)
    + row(col(img('devilutionx.png', hoog=400, rand=True),
              p('DevilutionX vandaag (devilutionx.com)', 22, '#595959'), flex='none', gap=8),
          col(card('Wat stond erin?', 'Namen van bestanden, functies, structuren en variabelen: alle naamkaartjes van de vorige slide.', size=29),
              card('Waarom is dat zo veel waard?', 'Namen en types raden kost **maanden**. Hier kon je ze opzoeken.', size=29),
              rood('Les voor jou', 'Eén vergeten debugbestand of **source map** in je release maakt al je strippen ongedaan.', size=29), gap=16), gap=32),
"""Wat gebeurt er als je één bestand vergeet? Daar bestaat een mooi verhaal over.

Diablo is een klassieker van Blizzard uit 1996. De broncode werd nooit vrijgegeven. Maar in 1998 verscheen een Japanse versie voor de PlayStation, en op die schijf stond per ongeluk een debugbestand. Daarin stonden alle namen: van bestanden, functies, structuren en variabelen. Alle naamkaartjes van de vorige slide dus.

Waarom is dat zo veel waard? Namen en types raden kost maanden werk. Hier kon je ze gewoon opzoeken. Fans gebruikten dat bestand als woordenboek, en in 2018 verscheen Devilution: broncode die, gecompileerd met de oude compiler, exact de originele Diablo oplevert. Daarop bouwde DevilutionX verder. Dankzij dat project draait Diablo vandaag op Linux, macOS, telefoons en consoles. Links zie je hoe dat er vandaag uitziet: een gevecht met de Butcher, een van de bekendste vijanden uit de game.

De les voor jou als ontwikkelaar: één vergeten debugbestand in je release maakt al je strippen ongedaan. Bij een webapp is dat bijvoorbeeld een source map. Controleer dus altijd wat je echt levert.""",
["1998: Japanse PlayStation-Diablo bevat per ongeluk een bestand met alle namen",
 "2018: Devilution, broncode die exact Diablo oplevert; DevilutionX draait overal",
 "Namen raden kost maanden; hier lagen ze klaar",
 "Les: geen debugbestanden of source maps meeleveren",
 "→ Deel 2: wat is reverse engineering?"],
    bron='github.com/diasurgical/devilution (README); DevilutionX-releases; afbeelding: devilutionx.com', case='Games'))

# ------------ deel 2: wat is RE ------------
A.append(divider('div-re', 'Deel 2', 'Wat is reverse engineering?', 'Hoe ga je van een programma naar begrip?',
"""Deel twee: wat is reverse engineering precies? We bekijken de definitie en waarom het nuttig is. Daarna zien we hoe je te werk gaat: met welk gereedschap, en in welke stappen.""",
["Definitie, twee soorten gereedschap, aanpak",
 "→ Definitie"]))

A.append(slide('kb-re', 'Wat is reverse engineering?',
    p('**Reverse engineering**: een afgewerkt product onderzoeken om te begrijpen **hoe het werkt**.', 40)
    + row(col(h3('Legitieme redenen'),
              ul(['**Malware** analyseren', '**Lekken** vinden, ook in je eigen software', 'Een update vergelijken: wat werd er **gerepareerd**?', '**Samenwerken** met een gesloten formaat of protocol', 'Oude software **bewaren** als de maker ermee stopt'], size=34)),
          col(h3('Ook misbruik'),
              ul(['Licenties en kopieerbeveiliging kraken', 'Cheats voor online games', 'Een product namaken'], size=34)), gap=56)
    + p('Het doel is **begrip**, niet de broncode terugkrijgen.', 36, ROOD),
"""Eerst de definitie. Reverse engineering betekent: een afgewerkt product onderzoeken om te begrijpen hoe het werkt. Bij software wil dat zeggen: je hebt enkel het programma, niet de broncode.

Links zie je een paar legitieme redenen: malware begrijpen, lekken vinden, een update vergelijken met de vorige versie om te zien wat er gerepareerd werd, samenwerken met een gesloten bestandsformaat, en oude software bewaren. Op de volgende slide gaan we daar dieper op in.

Rechts het misbruik. Met hetzelfde gereedschap kraak je licenties, bouw je cheats of maak je een product na. Hetzelfde gereedschap, een ander doel. Daarom eindigen we de les met de vraag wat mag.

En onthoud vooral de rode zin onderaan. Het doel is begrijpen, niet de originele broncode terugkrijgen. Die krijg je bijna nooit terug.""",
["Definitie: afgewerkt product onderzoeken om te begrijpen hoe het werkt",
 "Legitiem: malware, lekken, updates vergelijken, samenwerken, bewaren",
 "Misbruik: kraken, cheats, namaak",
 "Doel = begrip, niet de broncode",
 "Examen: definitie + drie legitieme redenen",
 "→ Waarom is dat nuttig? De legale kant"], kern=True))

A.append(slide('kb-legaal', 'Waarom is reverse engineering nuttig?',
    '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">'
    + card('Beveiligen', 'Begrijpen wat **malware** doet, en hoe je ze stopt. Lekken vinden **voor** een aanvaller dat doet.', size=31)
    + card('Laten samenwerken', 'Je software een **gesloten formaat** of protocol laten lezen. LibreOffice opent Word-bestanden, Linux praat met Windows-netwerken.', size=31)
    + card('Bewaren', 'Software laten leven als de maker **stopt** of failliet gaat: Flash, oude games, oude bedrijfssoftware.', size=31)
    + card('Herstellen', 'Een **fout** verbeteren als de leverancier het niet doet. Mag in de EU voor wie het programma rechtmatig heeft.', size=31)
    + card('Controleren', 'Nagaan of software doet wat ze **belooft**: welke gegevens verstuurt een app? Bedriegt een auto bij de uitlaattest?', size=31)
    + card('Leren', 'Begrijpen hoe goede software gebouwd is. Je **eigen** release onderzoeken zoals een aanvaller.', size=31)
    + '</div>'
    + p('Het is een **beroep**: malware-analist, pentester, beveiligingsonderzoeker, en bedrijven betalen **bug bounties** voor gevonden lekken.', 33, ROOD),
"""Reverse engineering klinkt als iets voor hackers en crackers. Maar het meeste reverse-engineeringwerk is volledig legaal, en vaak heel nuttig. Hier zie je zes doelen.

Beveiligen. Een antivirusbedrijf moet begrijpen wat een nieuwe malware doet, anders kan het die niet herkennen of stoppen. En wie een lek vindt voordat een aanvaller dat doet, kan het laten herstellen.

Laten samenwerken. LibreOffice kan Word-bestanden openen omdat mensen dat formaat ontrafeld hebben, lang voordat Microsoft het documenteerde. En Linux kan met Windows-netwerkschijven praten dankzij Samba. Daarover vertel ik zo meer.

Bewaren. Als een maker stopt of failliet gaat, is reverse engineering vaak de enige manier om software te laten leven. Denk aan Flash, aan oude games, maar ook aan bedrijfssoftware van een leverancier die verdwenen is.

Herstellen. In Europa mag wie een programma rechtmatig heeft, het decompileren om een fout te verbeteren. Dat besliste het Europees Hof in 2021, in een Belgische zaak. Selor, de dienst die toen de selectie-examens voor de federale overheid organiseerde, had software van een leverancier gedecompileerd om er fouten uit te halen. En dat mocht.

Controleren. Doet software wat ze belooft? Welke gegevens stuurt een app naar buiten? Bedriegt een auto bij de uitlaattest? Dat laatste verhaal zie je op de volgende slide.

En leren: begrijpen hoe goede software gebouwd is, en je eigen release onderzoeken zoals een aanvaller dat zou doen.

Tot slot de rode zin onderaan: het is ook een beroep. Malware-analisten, pentesters en beveiligingsonderzoekers doen dit elke dag. En veel bedrijven betalen bug bounties: een beloning voor wie een lek vindt en het netjes meldt.""",
["Zes legale doelen: beveiligen, samenwerken, bewaren, herstellen, controleren, leren",
 "Samenwerken: LibreOffice en Word, Samba en Windows",
 "Herstellen: Selor (Top System, HvJ 2021) mocht decompileren om fouten te verbeteren",
 "Beroep: malware-analist, pentester; bug bounties",
 "Examen: legale doelen met een voorbeeld",
 "→ Drie verhalen"], kern=True, bron='HvJ C-13/20 Top System t. Belgische Staat (06/10/2021)'))

A.append(slide('case-legaal', 'Drie keer reverse engineering voor het goede doel',
    row(lijstkaart('WannaCry (mei 2017)',
                   ['Ransomware legt **200.000+** computers plat in 150 landen, ook ziekenhuizen in het VK',
                    'Een onderzoeker leest de code en vindt een **onbestaand webadres** waar de malware naar vraagt',
                    'Hij registreert dat adres: de verspreiding **stopt**'], 'rood', size=28),
        lijstkaart('Dieselgate (2015)',
                   ['Onderzoekers **meten** dat VW-diesels op de weg veel meer uitstoten dan in het labo',
                    'Later lezen onderzoekers de **software** van de motorcomputer terug',
                    'Ze vinden de code die de **test herkent** en dan schoner rijdt'], 'blauw', size=28),
        lijstkaart('Samba (sinds 1992)',
                   ['Andrew Tridgell bekijkt het **netwerkverkeer** van Windows, pakket per pakket',
                    'Hij bouwt na hoe Windows bestanden deelt',
                    'Vandaag in bijna elke **NAS** en in Linux: samenwerken met Windows'], 'groen', size=28), gap=24, align='stretch')
    + p('Drie keer hetzelfde gereedschap als een cracker, maar met een ander **doel**: stoppen, controleren, laten samenwerken.', 33, ROOD),
"""Drie verhalen die tonen hoe waardevol reverse engineering kan zijn.

Links WannaCry, mei 2017. Die ransomware versleutelde de bestanden van meer dan tweehonderdduizend computers in honderdvijftig landen. Ook Britse ziekenhuizen werden getroffen, en daar moesten operaties uitgesteld worden. Een jonge Britse onderzoeker, Marcus Hutchins, analyseerde de code. Hutchins zag dat de malware een vreemd webadres probeerde te bereiken, een adres dat niet bestond, en registreerde dat adres zelf, voor ongeveer tien dollar. En wat bleek? Zodra dat adres antwoordde, stopte de malware. Het was een noodrem, een kill switch, en de verspreiding stopte. Zonder reverse engineering had niemand die noodrem gevonden.

In het midden Dieselgate. In 2014 maten onderzoekers van een Amerikaanse universiteit dat Volkswagen-diesels op de weg veel meer uitstootten dan in het labo. Merk op: dat is black-box. Ze keken niet in de software, ze maten gewoon wat er uit de uitlaat kwam. In 2015 gaf Volkswagen toe dat het de test bedroog, voor ongeveer elf miljoen auto's. Later lazen onderzoekers de software van de motorcomputer terug, en vonden ze precies hoe het werkte: code die herkent dat de auto op een testbank staat, en dan schoner rijdt. Reverse engineering als controle op een bedrijf dat de regels omzeilde.

Rechts Samba. Begin jaren negentig wilde Andrew Tridgell een Unix-computer bestanden laten delen met Windows-computers. Er bestond geen documentatie. Dus bekeek Tridgell het netwerkverkeer, pakket per pakket, en bouwde na wat Windows deed. Vandaag zit Samba in bijna elke NAS: het netwerkopslagtoestel dat je misschien thuis of op kantoor hebt staan.

Drie keer hetzelfde gereedschap als een cracker. Maar met een ander doel: een aanval stoppen, een bedrijf controleren, en systemen laten samenwerken.""",
["WannaCry 2017: 200.000+ pc's; Hutchins vindt onbestaand domein in de code → registreert → verspreiding stopt",
 "Dieselgate: eerst gemeten (black-box), daarna firmware teruggelezen: code die de test herkent; ± 11 mln auto's",
 "Samba: netwerkverkeer van Windows nagebouwd; vandaag in elke NAS",
 "Zelfde gereedschap, ander doel",
 "→ Van bytes naar iets leesbaars"],
    bron='NCSC (2017); EPA (18/09/2015); Contag e.a., IEEE S&P 2017; Tridgell, "How Samba was written" (2003)', case='Legaal'))

A.append(slide('kb-lagen', 'Van bytes naar iets leesbaars',
    tabel(['Laag', 'Hoe ziet het eruit?', 'Gereedschap'],
          [['Broncode', '`if (klant->punten > 100)`', 'Wat de ontwikkelaar schreef'],
           ['Pseudocode', '`if (arg0[2] <= 100)`', '**Decompiler**: een *reconstructie*, raadt namen en structuur'],
           ['Assembly', '`cmp w9, #100`', '**Disassembler**: een *vertaling* van de bytes, één op één'],
           ['Machinecode', '`1f 91 01 71`', 'Wat de processor uitvoert']], [18, 34, 48], 33)
    + row(card('Disassembler', 'Bytes → leesbare instructies. Betrouwbaar, maar laag niveau: duizenden kleine stapjes.', size=32),
          rood('Decompiler', 'Maakt er code van die op C lijkt. Handig, maar het is een **gok**: namen en types zijn verzonnen.', size=32), gap=32),
"""Hoe ga je nu van een programma naar iets wat een mens kan lezen? Lees de tabel van onder naar boven.

Helemaal onderaan staat machinecode: de bytes die de processor uitvoert. Daar kan geen mens iets mee. Een disassembler vertaalt die bytes één op één naar assembly. Dat zijn leesbare instructies, zoals: vergelijk dit getal met honderd. Een disassembler is betrouwbaar, maar werkt op heel laag niveau. Een kleine functie wordt al gauw tientallen regels.

Een decompiler gaat een stap verder. Die maakt er code van die op C lijkt: pseudocode. Kijk naar de tweede rij. De naam klant is arg0 geworden, het veld punten is gewoon plaats twee, en groter dan honderd is omgedraaid tot kleiner dan of gelijk aan honderd, met de twee takken van plaats gewisseld. Hetzelfde gedrag, een andere vorm.

Het belangrijkste verschil tussen de twee: een disassembler vertaalt, een decompiler reconstrueert. Een decompiler moet raden wat de variabelen zijn, en of iets een if was of een lus. Pseudocode is dus nooit de originele broncode.""",
["Machinecode → assembly (disassembler, vertaling) → pseudocode (decompiler, reconstructie)",
 "Decompiler raadt namen, types, structuur",
 "Pseudocode ≠ broncode: zelfde gedrag, andere vorm",
 "Examen: disassembler versus decompiler",
 "→ Lezen of laten draaien?"], kern=True))

A.append(slide('kb-statisch', 'Lezen of laten draaien?',
    row(col(lijstkaart('Static analysis: lezen',
                       ['Het bestand bekijken **zonder** het uit te voeren', '**+** Je ziet alles, ook code die zelden loopt', '**+** Veilig, ook bij malware', '**−** Ziet niet: **versleutelde** teksten, en waarden die pas tijdens het draaien ontstaan'], 'blauw', 30),
            card('Goede use case', 'Een **verdachte bijlage**: welke webadressen en bestandsnamen staan erin, zonder ze te openen? Of ons voorbeeld: `AP-2026` staat leesbaar in het bestand.', size=29), gap=20),
        col(lijstkaart('Dynamic analysis: laten draaien',
                       ['Uitvoeren en **meekijken**: debugger, profiler, logs, netwerk', '**+** Echte waarden, echt gedrag', '**+** Ziet ook wat het programma **ontsleutelt**', '**−** Ziet niet: code die nu niet loopt. Slimme malware merkt een VM op en houdt zich koest'], 'blauw', 30),
            card('Goede use case', '**GTA Online** (straks): een profiler toonde tijdens het laden waar de tijd naartoe ging. Lezen toont de code, niet hoeveel tijd ze kost.', size=29), gap=20), gap=40, align='stretch')
    + p('In de praktijk wissel je af: **lezen** levert een vermoeden, **laten draaien** toetst het.', 34, ROOD),
"""Er zijn twee manieren om een programma te onderzoeken, en elk heeft zijn eigen sterktes.

Links static analysis: lezen. Je bekijkt het bestand zonder het uit te voeren, met een disassembler of een decompiler. Het voordeel is dat je alles ziet, ook code die maar zelden loopt. En het is veilig, ook bij malware, want je voert niets uit. Maar lezen heeft een blinde vlek. Teksten die versleuteld zijn, zie je enkel als onzin. En waarden die pas ontstaan als het programma draait, zoals wat de gebruiker intypt of wat een server terugstuurt, staan niet in het bestand.

Eronder een goede use case. Iemand krijgt een verdachte bijlage. Je opent ze niet, maar je leest ze: welke webadressen en bestandsnamen staan erin? Dat is veilig, en het vertelt vaak al veel. Ons eigen voorbeeld is ook zo'n geval: AP-2026 staat gewoon leesbaar in het bestand.

Rechts dynamic analysis: laten draaien. Je voert het programma uit en kijkt mee. Met een debugger pauzeer je het programma en kijk je in het geheugen. Met een profiler zie je waar de tijd naartoe gaat. Of je bekijkt de logs en het netwerkverkeer. Zo zie je echte waarden en echt gedrag, ook wat het programma onderweg ontsleutelt. Maar ook dit heeft een blinde vlek: je ziet enkel het pad dat op dat moment loopt. En slimme malware merkt soms dat ze in een virtuele machine draait, en houdt zich dan gewoon koest.

De use case eronder komt straks nog terug: GTA Online. Een speler liet de game laden met een profiler erbij, en zag zo welke twee functies alle tijd opslokten. Door te lezen zie je de code, maar niet hoeveel tijd ze kost.

In de praktijk wissel je de twee af. Door te lezen bouw je een vermoeden op. Door het programma te laten draaien, toets je dat vermoeden.

Op de volgende slide zoomen we in op die blinde vlek van lezen: versleutelde gegevens.""",
["Statisch: lezen zonder uitvoeren; alles zien, veilig",
 "Ziet niet: versleutelde teksten, waarden die pas tijdens het draaien ontstaan",
 "Use case: verdachte bijlage lezen zonder te openen; AP-2026 leesbaar",
 "Dynamisch: uitvoeren en meekijken; echte waarden, ook wat ontsleuteld wordt",
 "Ziet niet: code die nu niet loopt; malware die een VM opmerkt",
 "Use case: GTA Online, profiler tijdens het laden",
 "Examen: voor- en nadelen van beide, met een voorbeeld",
 "→ Versleuteld, en toch leesbaar?"], kern=True))

A.append(slide('kb-geheugen', 'Versleuteld op schijf, leesbaar in het geheugen',
    flow(card('1. Op schijf', 'De code staat er **versleuteld**: `9f 3a c1 …`. Wie het bestand **leest**, ziet enkel onzin.', size=29),
         card('2. Bij gebruik', 'Het programma moet de code **ontsleutelen** om ze te vergelijken. Daarvoor heeft het de **sleutel** nodig.', size=29),
         rood('3. In het geheugen', 'Nu staat er `AP-2026`. Een **debugger** of geheugendump ziet de tekst, en vaak ook de sleutel.', size=29))
    + row(groen('Wél veilig: de aanvaller heeft de sleutel niet', 'Je laptop met **BitLocker** of **FileVault**: de sleutel komt uit je wachtwoord of zit in een beveiligingschip. Een **dief** die de schijf uitbouwt, ziet enkel onzin.', size=29),
          rood('Niet veilig: de aanvaller draait het programma zelf', 'De sleutel zit **in de app**: een kortingscode, een API-sleutel, kopieerbeveiliging. Wie de app draait, heeft de sleutel. Je koopt enkel **tijd**.', size=29), gap=28, align='stretch')
    + p('Encryptie beschermt tegen wie de sleutel **niet** heeft. Wie het programma draait, heeft hem.', 34, ROOD),
"""Dan die blinde vlek. Stel dat je de kortingscode versleutelt in je app. Is ze dan veilig?

Volg de drie stappen bovenaan. Op de schijf staat de code versleuteld. Wie het bestand leest, ziet enkel onzin. Tot zover gaat het goed.

Maar het programma moet de code van de klant ergens mee vergelijken. Op het moment dat het de geheime code nodig heeft, moet het die dus ontsleutelen. En om te ontsleutelen heeft het de sleutel nodig. Die sleutel moet dus ook in het programma zitten, of het programma moet hem kunnen berekenen.

En dan staat AP-2026 gewoon in het geheugen. Met een debugger pauzeer je het programma op het juiste moment en lees je de tekst. Of je maakt een geheugendump: een kopie van alles wat op dat moment in het geheugen staat. Vaak vind je daar ook de sleutel zelf, en dan kan je meteen alles ontsleutelen.

Is versleutelen dan zinloos? Nee. Alles hangt af van één vraag: wie heeft de sleutel?

Links het geval waarin het wél veilig is. Je laptop met BitLocker of FileVault. De sleutel komt uit je wachtwoord, of zit in een beveiligingschip in je laptop. Steelt iemand je laptop en bouwt die de schijf uit, dan ziet die persoon enkel onzin. De aanvaller heeft de sleutel niet. Natuurlijk staan je bestanden ontsleuteld in het geheugen terwijl je werkt, maar dan zit jij achter je eigen toestel. Hetzelfde geldt voor bestanden die je zelf versleutelt voor je ze in de cloud zet: de cloudaanbieder heeft de sleutel niet.

Rechts het geval waarin het niet veilig is: de aanvaller draait het programma zelf, op de eigen computer. Dan moet de sleutel mee in de app zitten. Denk aan een kortingscode, een API-sleutel of kopieerbeveiliging. Wie de app draait, heeft dus ook de sleutel. Versleutelen maakt het werk moeilijker, maar je koopt enkel tijd. Dat is precies het probleem van Denuvo, dat we straks zien.

Onthoud de rode zin. Encryptie beschermt tegen wie de sleutel niet heeft. Wie het programma draait, heeft hem. Daarom is ook hier het echte antwoord: zet het geheim niet in de app, maar laat de server beslissen.""",
["Op schijf versleuteld: lezen ziet onzin",
 "Bij gebruik ontsleutelen → tekst, en vaak de sleutel, in het geheugen",
 "Debugger of geheugendump ziet AP-2026",
 "Veilig: BitLocker/FileVault tegen een dief; de aanvaller heeft de sleutel niet",
 "Niet veilig: sleutel in de app (kortingscode, API-sleutel, DRM): enkel tijd",
 "Encryptie beschermt tegen wie de sleutel niet heeft",
 "Examen: wanneer helpt versleutelen wel, en wanneer niet?",
 "→ Hoe pak je het aan?"], kern=True))

A.append(slide('kb-werkwijze', 'De aanpak in vier stappen',
    flow(card('1. Verkennen', 'Wat voor bestand is het? Welke **teksten** staan erin? Welke bibliotheken gebruikt het?', size=29),
         card('2. Zoeken', 'Waar zit het interessante deel? Volg een **spoor**: een foutmelding, een tekst, een netwerkverzoek.', size=29),
         card('3. Begrijpen', 'Lees dat stukje, geef dingen **namen**, maak een vermoeden.', size=29),
         card('4. Toetsen', 'Klopt het vermoeden? **Laat het draaien**, verander iets, meet.', size=29))
    + row(rood('In ons voorbeeld', 'De tekst `AP-2026` staat gewoon leesbaar in een C-programma. Stap 1 is meteen raak.', size=31),
          card('Schrijf op wat je zeker weet', '**Gezien**, **afgeleid** of **gegokt**? Dat onderscheid komt terug bij AI-agents.', size=31), gap=32, align='stretch'),
"""Hoe pak je zo'n onderzoek concreet aan? In vier stappen.

Stap één is verkennen. Wat voor bestand is het: een Windows-programma, een Mac-app, een Android-app, Java? Welke teksten staan er leesbaar in? Welke bibliotheken gebruikt het? Dat kost een paar minuten en levert vaak al verrassend veel op.

Stap twee is zoeken. Een programma is groot, en je wil enkel het stukje dat je interesseert. Dat vind je door een spoor te volgen: een foutmelding die je op het scherm zag, een tekst, een netwerkverzoek. Je vraagt je af: waar wordt die tekst gebruikt? Daar zit de code die je zoekt.

Stap drie is begrijpen. Je leest dat stukje, je geeft functies en variabelen een zinvolle naam, en je vormt een vermoeden.

Stap vier is toetsen. Klopt dat vermoeden? Laat het programma draaien, verander iets en kijk wat er gebeurt.

In ons voorbeeld is stap één meteen raak. In het gecompileerde C-programma staat de tekst AP-2026 gewoon leesbaar.

En nog een goede gewoonte: schrijf bij elke bewering op of je het gezien hebt, afgeleid, of gegokt. Dat onderscheid komt straks terug bij de AI-agents.""",
["Verkennen → zoeken (spoor volgen) → begrijpen → toetsen",
 "Voorbeeld: AP-2026 staat leesbaar in het C-programma",
 "Noteer: gezien, afgeleid of gegokt",
 "Examen: de vier stappen",
 "→ Case: GTA Online"], kern=True))

A.append(slide('case-gta', 'GTA Online: zes minuten laden, en waarom',
    tabel(['Stap', 'Wat een speler deed (februari 2021)'],
          [['1. Verkennen', 'Laden duurt **± 6 minuten**, en één processorkern staat al die tijd op 100%'],
           ['2. Zoeken', 'Een **profiler** toont waar de processor zijn tijd verliest: twee functies'],
           ['3. Begrijpen', 'De game leest een lijst van **63.000 items** (10 MB tekst) en doet dat extreem inefficiënt: bij elk item opnieuw de hele tekst doorlopen, en elk item vergelijken met alle vorige'],
           ['4. Toetsen', 'Beide functies vervangen door een snelle versie: **1 min 50 s**']], [18, 82], 31)
    + row(groot_getal('−69%', 'laadtijd, **zonder** broncode', size=96),
          groot_getal('$10.000', 'beloning van Rockstar, dat het daarna zelf repareerde', size=96), gap=40),
"""Een echt verhaal met precies die vier stappen.

Begin 2021 duurde het laden van GTA Online al jaren ongeveer zes minuten. Iedereen klaagde, maar één speler wou weten waarom.

Eerst verkennen. Tijdens het laden stond één processorkern de hele tijd op honderd procent. De game was dus aan het rekenen, niet aan het wachten op het netwerk of op de schijf.

Dan zoeken. Met een profiler, een tool die toont waar een programma zijn tijd verliest, vond de speler twee functies die verantwoordelijk waren.

Dan begrijpen. De game laadde een lijst van zo'n 63.000 items uit een tekstbestand van tien megabyte. Bij elk item liep de code opnieuw door de hele resterende tekst. En elk nieuw item werd vergeleken met alle vorige. Dubbel werk dus, dat je in een les algoritmen kwadratisch zou noemen.

En toetsen. De speler verving beide functies door een snelle versie, en de laadtijd zakte naar één minuut vijftig.

Rockstar betaalde een beloning van tienduizend dollar en repareerde het daarna zelf. Een buitenstaander vond dus zonder broncode een fout die het bedrijf zelf jaren gemist had.""",
["Verkennen: één kern op 100% tijdens het laden",
 "Zoeken: profiler wijst twee functies aan",
 "Begrijpen: 63.000 items, telkens de hele tekst opnieuw doorlopen",
 "Toetsen: vervangen → 1 min 50 s (−69%)",
 "Rockstar: $10.000 en zelf gerepareerd",
 "→ Deel 3: waarom is het moeilijk?"],
    bron='nee.lv, "How I cut GTA Online loading times by 70%" (28/02/2021); Game Developer (15/03/2021)', case='Games'))

# ------------ deel 3: waarom moeilijk ------------
A.append(divider('div-moeilijk', 'Deel 3', 'Waarom is het moeilijk?', 'En waarom is een C#-programma bijna open en een Rust-programma niet?',
"""Deel drie. Als de geheime code gewoon leesbaar in het C-programma staat, waarom noemen we reverse engineering dan moeilijk? En waarom is de ene taal zo veel opener dan de andere? Daar gaat dit deel over.""",
["Wat gaat er verloren bij compileren?",
 "Waarom verschillen talen zo?",
 "→ Informatie weggooien"]))

A.append(slide('kb-verlies', 'Compileren is informatie weggooien',
    row(lijstkaart('Verdwijnt', ['**Namen** van variabelen en functies', '**Types** en structuren', '**Commentaar**', 'Waar een functie begint en eindigt', 'Abstracties: klassen, generics, ownership'], 'rood', 33),
        lijstkaart('Blijft', ['Het **gedrag**', '**Getallen** (100, 10, 25)', '**Teksten**, tenzij verborgen', 'Aanroepen naar het besturingssysteem: bestanden, netwerk'], 'groen', 33), gap=40, align='stretch')
    + p('Een decompiler vindt dus **een** programma dat hetzelfde doet, nooit **het** programma dat jij schreef.', 36, ROOD),
"""Dit is de kern van het hele onderwerp: compileren gooit informatie weg.

Wat verdwijnt er? Links zie je het. De namen van variabelen en functies. Types en structuren. Commentaar. Vaak zelfs waar een functie begint en eindigt. Alle abstracties waarmee jij nadacht, zoals klassen, generics en ownership.

En wat blijft? Rechts. Het gedrag, want het programma moet nog altijd hetzelfde doen. Getallen zoals honderd, tien en vijfentwintig. Teksten, tenzij iemand ze bewust verbergt. En aanroepen naar het besturingssysteem, zoals een bestand openen of een netwerkverbinding maken.

Vergelijk het met een taart. Je kan proeven wat erin zit, en een recept schrijven dat dezelfde taart oplevert. Maar de notities in de kantlijn van het originele recept krijg je nooit terug.

Daarom vindt een decompiler altijd een programma dat hetzelfde doet, maar nooit het programma dat jij geschreven hebt. Er bestaan oneindig veel broncodes die hetzelfde gedrag geven.""",
["Verdwijnt: namen, types, commentaar, functiegrenzen, abstracties",
 "Blijft: gedrag, getallen, teksten, systeemaanroepen",
 "Taart: smaak terugvinden, kantlijnnotities nooit",
 "Een programma, niet hét programma",
 "Examen: wat verdwijnt en wat blijft, met voorbeelden",
 "→ Case: kan je toch hét programma terugvinden?"], kern=True))

A.append(slide('case-matching', 'Super Mario 64: byte per byte terug',
    flow(card('1. Schrijf C', 'Een mens, of tegenwoordig een AI, schrijft een versie van één functie', size=30),
         card('2. Compileer', 'Met de **originele compiler** van 1996, dezelfde instellingen', size=30),
         card('3. Vergelijk', 'Zijn de bytes **exact gelijk** aan die in de game?', size=30),
         card('4. Ja of nee', 'Ja: volgende functie. Nee: herschrijf.', size=30))
    + row(card('Waarom lukte het net hier?', 'Nintendo compileerde de eerste versies **zonder optimalisatie**. De machinecode lijkt dus nog sterk op de broncode.', size=31),
          card('Een programma of het programma?', 'Exact dezelfde bytes, maar de **namen en het commentaar zijn verzonnen** door de fans.', size=31),
          rood('Nintendo, mei 2020', 'Takedowns tegen de pc-versie. De broncode, die je **eigen** game nodig heeft om te bouwen, bleef online.', size=31), gap=28, align='stretch'),
"""Kan je dan toch het originele programma terugvinden? In één bijzonder geval bijna wel. Dat heet matching decompilation, en het bekendste voorbeeld is Super Mario 64.

Bovenaan zie je hoe het werkt. Fans nemen één functie uit de game en schrijven er C-code voor. Die compileren ze met de originele compiler uit 1996, met dezelfde instellingen. Dan vergelijken ze: zijn de bytes exact gelijk aan die in de game? Zo ja, door naar de volgende functie. Zo nee, herschrijven tot het past. De compiler is dus de scheidsrechter. En dat duizenden functies lang.

Waarom lukte dat net bij Mario 64? Nintendo had de eerste versies gecompileerd zonder optimalisatie. Daardoor leek de machinecode nog sterk op de broncode.

Het resultaat geeft exact dezelfde game. Maar is het ook het programma? Nee. De namen en het commentaar zijn verzonnen door de fans. Het gedrag is gelijk, de gedachten van de ontwikkelaars niet.

In mei 2020 liet Nintendo de pc-versie die eruit voortkwam offline halen. De broncode zelf bleef online, want om die te bouwen heb je je eigen exemplaar van de game nodig. Onthoud deze aanpak: hij komt terug bij de AI-agents.""",
["Functie per functie: C schrijven → originele compiler → bytes vergelijken",
 "Lukte omdat Mario 64 niet geoptimaliseerd gecompileerd was",
 "Zelfde bytes, verzonnen namen",
 "Nintendo 2020: pc-port offline, broncode (eigen game nodig) bleef",
 "→ Waarom verschillen talen zo?"],
    bron='github.com/n64decomp/sm64 (Makefile); TorrentFreak (08/05/2020)', case='Games'))

A.append(slide('kb-ladder', 'De ladder: van bijna open naar heel moeilijk',
    tabel(['Niveau', 'Voorbeelden', 'Waarom?'],
          [['1. Bijna open', 'Python, Java, Kotlin, C#, gewone JavaScript', 'Bytecode met **namen en types**, of gewoon broncode'],
           ['2. Namen weg', 'Geminificeerde JavaScript, Android-apps', 'Structuur en teksten blijven'],
           ['3. Tussenin', 'Go, Swift, Unity-games, WebAssembly', 'Machinecode, maar de runtime bewaart **namen**'],
           ['4. Moeilijk', 'C en C++, gestript', 'Weinig info, wel goede tools'],
           ['5. Heel moeilijk', '**Rust**, gestript', 'Kopieën, inlining, extra controles'],
           ['6. Extreem', 'Bewust verborgen code (Denuvo, VMProtect)', 'Eigen geheime instructieset']], [20, 40, 40], 31)
    + p('Het gaat niet om de taal, maar om **wat je levert**: bytecode met namen, of kale machinecode?', 33, ROOD),
"""Niet elke taal is even moeilijk om terug te lezen. Deze ladder helpt je redeneren.

Niveau één is bijna open. Java, Kotlin en C# leveren bytecode, en daarin staan de namen van klassen, methodes en velden nog. Een decompiler maakt er bijna de originele code van. Python en JavaScript lever je vaak zelfs gewoon als broncode.

Op niveau twee zijn de namen vervangen door a, b en c, zoals bij geminificeerde JavaScript of bij veel Android-apps. Maar de structuur blijft staan.

Niveau drie zit tussenin. Go, Swift en Unity-games leveren machinecode, maar hun runtime heeft namen nodig, bijvoorbeeld voor foutmeldingen. Die namen blijven dus in het bestand.

Niveau vier is klassieke C en C++ zonder symbolen. Niveau vijf is gestripte Rust: door de kopieën, de inlining en de extra controles die we zagen, is dat nog moeilijker. En niveau zes is code die bewust omgezet is naar een eigen, geheime instructieset. Daar komen we bij de bescherming op terug.

De les van deze slide: het gaat niet zozeer om de taal, maar om wat je levert. Bytecode met namen, of kale machinecode.""",
["1: Java/C#/Python (namen in bytecode) · 2: namen weg · 3: Go/Swift/Unity (runtime bewaart namen)",
 "4: C/C++ gestript · 5: Rust gestript · 6: bewust verborgen (Denuvo)",
 "Niet de taal, wel wat je levert",
 "Examen: talen plaatsen en motiveren",
 "→ Case: Minecraft"], kern=True))

A.append(slide('case-minecraft', 'Minecraft: Java, verborgen namen en een ommekeer',
    tijdlijn([('2009', 'Minecraft Java Edition: alle namen vervangen door `a`, `b`, `c`'),
              ('2010+', 'De community **raadt de namen** zelf, voor elke update opnieuw'),
              ('2019', 'Mojang publiceert zelf de **echte namen**, onder een beperkte licentie'),
              ('dec 2025', 'Eerste versie waarin de namen **niet meer verborgen** zijn')], size=28)
    + row(card('Waarom kon dat?', 'Java-bytecode staat op niveau 1 à 2: structuur, types en teksten bleven, enkel de **namen** waren weg.', size=31),
          card('Waarom gaf Mojang toe?', 'Een enorme modding-community moest bij elke update opnieuw raden. Verbergen kostte meer dan het opbracht.', size=31),
          rood('Leesbaar is geen open source', 'De licentie bleef dezelfde. Lezen kan, kopiëren mag niet zomaar.', size=31), gap=28, align='stretch'),
"""Een voorbeeld van niveau één en twee: Minecraft.

Minecraft Java Edition werd vanaf het begin geleverd met verborgen namen. Klassen en methodes heetten gewoon a, b en c. Maar Java-bytecode bewaart de structuur, de types en de teksten. De community kon dus alles lezen, en raadde de namen zelf. Voor elke nieuwe versie opnieuw. Een enorm werk.

In 2019 gaf Mojang zelf de echte namen vrij, onder een beperkte licentie. En sinds december 2025 zijn de namen zelfs helemaal niet meer verborgen. Waarom die ommekeer? Er was een enorme modding-community die bij elke update opnieuw moest raden. Het verbergen kostte meer dan het opbracht.

Let wel op: leesbaar is niet hetzelfde als open source. De licentie bleef dezelfde. Je mag de code lezen, maar je mag ze niet zomaar kopiëren.""",
["2009: namen verborgen (a, b, c); community raadt ze zelf",
 "Kon omdat Java-bytecode structuur en types bewaart",
 "2019: Mojang geeft namen vrij; dec. 2025: niet meer verborgen",
 "Leesbaar ≠ open source",
 "→ En Rust?"],
    bron='fabricmc.net/2025/10/31/obfuscation.html; minecraft.wiki', case='Games'))

A.append(slide('kb-rust-moeilijk', 'Waarom Rust zo moeilijk is, en wat het toch verraadt',
    row(groot_getal('180 bytes', 'machinecode voor onze kortingsfunctie in **C**', size=88),
        groot_getal('221.436 bytes', 'hetzelfde programma in **Rust**: meer dan 1.200 keer meer', size=88), gap=40)
    + row(lijstkaart('Moeilijk', ['Alles zit in **één groot bestand**, ook de standaardbibliotheek', '**Kopieën** en ingevulde functies', 'Extra **controles** die je niet schreef', 'Teksten in stukjes, niet als geheel'], 'rood', 30),
          lijstkaart('Verraadt toch', ['**Foutmeldingen** van panics, met bestandsnamen', 'Namen van gebruikte **bibliotheken** (crates)', 'Welke **versie** van de compiler', 'Herkenbare stukken van de standaardbibliotheek'], 'groen', 30), gap=40, align='stretch'),
"""En dan Rust. Waarom staat het zo hoog op de ladder? Kijk naar de twee getallen bovenaan, uit onze eigen proef. De kortingsfunctie in C is 180 bytes machinecode. Hetzelfde programma in Rust: meer dan 220.000 bytes. Dat is meer dan twaalfhonderd keer zoveel.

Hoe komt dat? Links zie je de oorzaken. Rust stopt de hele standaardbibliotheek mee in het bestand. De compiler maakt kopieën en vult functies in, zoals we in het eerste deel zagen. Hij voegt controles toe die je nooit geschreven hebt. En teksten worden soms in stukjes vergeleken, waardoor je AP-2026 niet meer als één geheel terugvindt. Je zoekt een naald in een hooiberg, en de naald is in stukken geknipt.

Maar rechts zie je dat Rust ook dingen verraadt. De foutmeldingen van panics staan in het bestand, met de namen van de bronbestanden erbij. Ook de namen van de gebruikte bibliotheken, en welke versie van de compiler gebruikt werd.

Microsoft gebruikt dat om malware in Rust te analyseren. Ze bouwen dezelfde bibliotheken zelf, herkennen ze in het bestand en strepen ze weg. Wat overblijft, is de code die de maker zelf geschreven heeft.""",
["C: 180 bytes; Rust: 221.436 bytes (> 1.200×)",
 "Moeilijk: alles in één bestand, kopieën, extra controles, teksten in stukjes",
 "Verraadt: panic-meldingen, crates, compilerversie",
 "Microsoft: bibliotheken herkennen en wegstrepen",
 "Examen: twee oorzaken en twee verraders",
 "→ Deel 4: kan je je software beschermen?"], kern=True, bron='eigen proef, 30/11/2026; Microsoft Security Blog, RIFT (27/06/2025)'))
