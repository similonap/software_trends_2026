"""Slides deel A: intro, Rust, wat is reverse engineering, waarom is het moeilijk.

Vereenvoudigde versie (december 2026) voor derdejaarsstudenten zonder voorkennis van native code of RE-tools.
De uitgebreide versie (108 slides) staat in de git-geschiedenis (commit f6e9044).
"""
from helpers import *

A = []

A.append(cover(
"""Welkom bij Software Trends. Vandaag: reverse engineering, een afgewerkt programma onderzoeken zonder de broncode. Hoeveel haal je terug uit het bestand dat je computer uitvoert? Voorkennis van assembly, C of tools is niet nodig.

We werken met verhalen: games die fans heropbouwden, kopieerbeveiliging en cheats, een gelekte GTA VI en een Photoshop-kloon van AI-agents. De rode draad: compileren gooit veel weg, maar nooit het gedrag. Met genoeg tijd vind je dat terug, en AI maakt die tijd korter.""",
["Geen voorkennis nodig: ideeën, geen assembly",
 "Verhalen: games, kopieerbeveiliging, GTA VI, PhotoCraft",
 "Rode draad: compileren gooit informatie weg, maar nooit het gedrag",
 "→ Het plan"]))

A.append(slide('agenda', 'Agenda',
    ul(['De basis van Rust, en waarom iedereen ernaar herschrijft',
        'Wat is reverse engineering?',
        'Waarom is het moeilijk, en voor welke talen?',
        'Kan je je software beschermen?',
        'Praktijk: web- en mobiele apps, en GTA VI op pc',
        'Gereedschap en praktijk: Adobe-software die blijft leven',
        'Trend 1: AI-agents als reverse engineers',
        'Trend 2: nabouwen zonder te kijken (black-box en clean room)',
        'Wat mag? Recht en ethiek'], size=37)
    + spacer()
    + '<p style="font-size:32px;line-height:1.4;color:#595959">Slides met <span style="color:#C00000">Kernbegrip</span> rechtsboven zijn examenstof. Slides met een blauw label <span style="color:#FFFFFF;background:#1F3864;padding:0 10px;font-weight:700">CASE</span> tonen een begrip in de praktijk: context, geen examenstof.</p>',
"""Zo ziet de les eruit. Eerst de basis van Rust, en waarom zoveel bedrijven naar Rust herschrijven: Rust is een van de moeilijkste talen om terug te lezen en komt de hele les terug. Daarna wat reverse engineering is, waarom het moeilijk is, en waarom de ene taal opener is dan de andere.

Dan de verdediging: wat ziet iemand van je webapp, mobiele app en API? Met GTA VI een grote game. Daarna het gereedschap, en wat er met Adobe-software gebeurt als Adobe stopt.

We eindigen met AI-agents die zelf reverse engineeren, programma's nabouwen zonder in de code te kijken, en wat de wet toelaat.

Het rode label Kernbegrip is examenstof. Het blauwe label CASE is een praktijkvoorbeeld: de cijfers moet je niet kennen, het begrip wel.""",
["Rust → wat is RE → waarom moeilijk → bescherming",
 "Praktijk: web- en mobiele apps, GTA VI, Adobe",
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
"""Eerst een voorbeeld dat de hele les terugkomt. Een webshop-app geeft 10% korting vanaf 100 klantenpunten, en wie de geheime code AP-2026 kent, krijgt er nog 25% bij.

De code links is C, maar lees het als pseudocode. Regel 3 zet de korting op nul, regel 4 telt 10 bij boven 100 punten, en op regel 6 vergelijkt strcmp de ingetypte code met AP-2026: gelijk, dan komt er 25 bij. Twee keer een if en één tekstvergelijking.

De vraag van deze les: iemand heeft enkel de geïnstalleerde app. Kan die de geheime code vinden? Wat denken jullie? (Laat even reageren.)

Het antwoord is ja. Hoe, waarom de ene taal moeilijker is en wat je eraan doet, zien we de rest van de les. Al verklapt: beter verstoppen is niet het antwoord.""",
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
"""Reverse engineering gebeurt elke dag, in software die je kent. Zes voorbeelden die later terugkomen.

GTA Online, van Rockstar, de maker van de GTA-games: een speler vond zonder broncode waarom het laden 6 minuten duurde, maakte het 70% korter en kreeg 10.000 dollar van Rockstar. Super Mario 64: fans schreven de broncode opnieuw, byte per byte dezelfde game. GTA VI: een gelekte Xbox-versie draaide twee weken na de release half op pc, en Take-Two, de uitgever van Rockstar, liet 13.900 projecten offline halen.

Onderaan Flash, de browserplugin waarmee je vroeger games en animaties speelde: Adobe stopte en vrijwilligers bouwden de speler na in Rust. PhotoCraft: een Photoshop-kloon van AI-agents, zonder in Adobes code te kijken. En Denuvo, een kopieerbeveiliging voor pc-games: een econoom rekende uit wat 3 maanden kopieerbeveiliging in games oplevert.

Bij elk van die verhalen zie je later het blauwe label CASE.""",
["GTA Online, Mario 64, GTA VI, Flash, PhotoCraft, Denuvo",
 "Blauw CASE-label = voorbeeld bij een begrip",
 "→ Eerst: de basis van Rust"]))

# ------------ deel 1: Rust ------------
A.append(divider('div-rust', 'Deel 1', 'De basis van Rust', 'Waarom begint een les over reverse engineering met Rust?',
"""Het eerste deel: de basis van Rust. Waarom Rust, in een les over reverse engineering?

Ten eerste is het een van de populairste nieuwe talen voor systeemsoftware: Windows, Linux, Android en de grote browsers gebruiken het al. Ten tweede is gecompileerde Rust een van de moeilijkste dingen om terug te lezen, en dat begrijpen leert ons veel over reverse engineering.""",
["Rust: populair voor systeemsoftware (Windows, Linux, Android, browsers)",
 "Waarom herschrijft iedereen naar Rust?",
 "Gecompileerde Rust is moeilijk terug te lezen: waarom?",
 "→ Wat is Rust?"]))

A.append(slide('kb-rust', 'Wat is Rust?',
    p('**Rust** is een gecompileerde taal die **geheugenveilig** is **zonder garbage collector**.', 38)
    + tabel(['', 'C / C++', 'Java / C#', 'Rust'],
            [['Wie ruimt geheugen op?', 'De programmeur', 'Garbage collector, tijdens het draaien', 'De **compiler** voegt het opruimen toe'],
             ['Fout met geheugen', 'Compileert gewoon, crasht of lekt later', 'Voorkomen door de runtime', '**Compileert niet**'],
             ['Wat lever je aan de gebruiker?', 'Machinecode', 'Bytecode, **met namen en types**', 'Machinecode']], [24, 22, 28, 26], 32)
    + rood('Onthoud de laatste rij', '**Machinecode** voert de processor zelf uit. **Bytecode** is een tussentaal voor een virtuele machine (de JVM, .NET) en bewaart veel meer. Wat je levert, bepaalt straks hoe makkelijk iemand je programma kan teruglezen.', size=32, flex='none'),
"""Rust is gecompileerd, net als C en C++. De processor begrijpt enkel machinecode, getallen die elk een heel kleine opdracht zijn, en de compiler vertaalt je code daar op voorhand naar.

Het verschil met C: Rust is geheugenveilig zonder garbage collector. Geheugenveilig betekent dat je programma nooit geheugen leest of overschrijft dat het niet hoort te gebruiken. In C geef je geheugen zelf vrij. Vergeet je het, dan lekt je programma. Gebruik je het na het vrijgeven, dan heb je een beveiligingslek, een use-after-free, en toch compileert het. Zulke fouten zitten achter een groot deel van de lekken in Windows en Chrome. Java en C# ruimen op met een garbage collector: een onderdeel van de runtime, de software die je programma laat draaien, dat tijdens het draaien het geheugen opruimt dat niemand nog gebruikt. Rust controleert vooraf wie eigenaar is en voegt zelf de opruimcode toe: fout gebruik compileert niet.

De laatste rij: Java en C# leveren bytecode, een tussentaal die niet de processor maar een virtuele machine uitvoert, zoals de JVM bij Java of .NET bij C#. Die bytecode bewaart de namen en types. C en Rust leveren enkel machinecode. De drie manieren van geheugenbeheer moet je kunnen uitleggen.""",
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
"""Het hart van Rust zijn twee regels. Links ownership: elke waarde heeft één eigenaar, en verdwijnt die, dan wordt ze opgeruimd. Op regel 2 is a eigenaar van de tekst Noor, op regel 3 gaat die naar b. In Java wijzen ze dan allebei naar hetzelfde object. In Rust verhuist het eigendom, en a gebruiken op regel 4 geeft een compileerfout. Anders ruim je hetzelfde geheugen twee keer op, een klassiek lek in C.

Rechts borrowing: & om te lezen op regel 3, &mut om te schrijven op regel 5. Veel lezers of één schrijver, nooit allebei, zoals in een gedeeld document.

Na het compileren blijft daar niets van over: een lening is gewoon een adres, een huisnummer in het geheugen. Ownership en borrowing uitleggen, en zeggen wat overblijft: examenstof.""",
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
"""Rust heeft geen null. In Java of C# crasht een vergeten null-controle met een null pointer exception.

Misschien geen waarde? Dan geeft een functie een Option: Some met een waarde, of None. Het zesde element van een lijst met twee geeft None, en we drukken af: geen zesde klant. Kan het mislukken, dan een Result: Ok, of Err met een foutmelding, zoals de functie deel bij delen door nul.

Met match behandel je elk geval apart, zoals een switch in Java, maar de compiler controleert dat je geen geval vergeet.

Ook deze types verdwijnen bij het compileren. Wie terugleest, ziet getallen in het geheugen en moet zelf herkennen dat het ooit een Option of Result was.""",
["Option: Some(waarde) of None, vervangt null",
 "Result: Ok(resultaat) of Err(fout), vervangt exceptions",
 "match: de compiler dwingt je elk geval te behandelen",
 "Ook deze types verdwijnen bij het compileren",
 "Examen: Option en Result uitleggen",
 "→ Waarom Rust, en niet een andere taal?"], kern=True))

A.append(slide('kb-rust-waarom', 'Waarom Rust? Vergeleken met andere talen',
    p('Rust is de enige gangbare taal die **zo snel is als C** én **geheugenveilig**.', 36)
    + tabel(['Taal', 'Geheugenveilig?', 'Zonder garbage collector?', 'Typisch gebruikt voor'],
            [['C / C++', '**nee**', 'ja', 'Besturingssystemen, browsers, games, embedded'],
             ['Zig', 'veiliger dan C, maar **nee**', 'ja', 'Bun (tot 2026), de terminal Ghostty'],
             ['Go', 'ja', '**nee**', 'Cloud: Docker, Kubernetes'],
             ['Java / C#', 'ja', '**nee**, plus een runtime', 'Servers, Android-apps, bedrijfssoftware'],
             ['**Rust**', '**ja**', '**ja**', 'Waar C en C++ zaten: kernels, browsers, tools']], [16, 24, 26, 34], 27)
    + row(card('Geen data races', 'Twee threads die tegelijk hetzelfde aanpassen: **compileert niet**. Dezelfde regel als bij borrowing.', size=27),
          card('Praat met C', 'Rust roept C-code op, en omgekeerd. Je kan een programma **stuk per stuk** vervangen.', size=27),
          card('Cargo', 'Eén tool om te bouwen, te testen en bibliotheken te gebruiken. In C en C++ is dat al decennia een gevecht.', size=27),
          rood('De prijs', 'Een **steile leercurve**: de compiler weigert veel. En compileren duurt lang.', size=27), gap=24, align='stretch'),
"""Rust is de enige gangbare taal die zo snel is als C en tegelijk geheugenveilig.

C en C++ zijn snel maar niet veilig, en zitten in besturingssystemen, browsers, games en embedded software, de code in apparaten zoals routers en auto's. Zig, een jongere systeemtaal, is veiliger, maar ook niet geheugenveilig. Zig zit onder meer in Bun, een JavaScript-runtime zoals Node.js, en in de terminal Ghostty. Go, Java en C# zijn veilig maar hebben een garbage collector, Java en C# ook een runtime: prima voor een server, niet voor een kernel, de kern van het besturingssysteem, of een stuurprogramma. Rust heeft twee keer ja.

Onderaan drie pluspunten. Geen data races: twee threads die tegelijk dezelfde gegevens aanpassen, met een onvoorspelbaar resultaat. Rust praat met C. En Cargo, zoals npm bij JavaScript. Rechts de prijs: moeilijk om te leren, een strenge compiler en lange compileertijden. Hoe zouden jullie reageren als de compiler je code tien keer na elkaar weigert? (Laat even reageren.)

Rust plaatsen tegenover C en C++ en talen met een garbage collector: dat moet je kunnen.""",
["Enige gangbare taal: snel als C én geheugenveilig",
 "C/C++ en Zig: geen GC, niet veilig · Go, Java, C#: veilig, wel GC",
 "Rust: beide → kan waar C/C++ zaten",
 "Extra: geen data races, praat met C (stuk per stuk), Cargo",
 "Prijs: steile leercurve, trage compilatie",
 "Examen: Rust plaatsen tegenover C/C++ en talen met een garbage collector",
 "→ Waarom herschrijft iedereen naar Rust?"], kern=True))

A.append(slide('kb-herschrijven', 'Waarom herschrijft iedereen naar Rust?',
    row(col(groot_getal('70%', 'van de ernstige lekken bij Microsoft en in Chrome zijn **geheugenfouten**', size=110),
            groot_getal('76% → &lt;20%', 'Android: aandeel geheugenlekken van 2019 naar 2025, door nieuwe code in Rust', kleur='#375623', size=88),
            flex='0.85', gap=36),
        col(row(card('1. Veiligheid', 'Een hele klasse lekken, zoals use-after-free, verdwijnt. Het lek **compileert niet**.', size=28),
                card('2. De overheid duwt', 'De Amerikaanse CISA en FBI: wie kritieke software in C/C++ maakt, publiceert tegen **1/1/2026** een plan om dat af te bouwen.', size=28), gap=20, align='stretch'),
            row(card('3. Het kan stap voor stap', 'Rust praat met C. Google: lekken zitten vooral in **nieuwe** code. Schrijf die in Rust, en laat oude, beproefde code staan.', size=28),
                card('4. AI maakt het goedkoop', 'Microsoft-onderzoek mikt op "1 engineer, 1 month, **1 million lines**". Bun ging met Claude van Zig naar Rust.', size=28), gap=20, align='stretch'),
            gap=20), gap=40)
    + rood('Maar', 'Geheugenveilig is **niet** hetzelfde als correct. Een rewrite moet al het oude **gedrag** behouden, ook de rare kantjes.', size=31, flex='none'),
"""Waarom nu overal Rust? Microsoft en Chrome vonden elk: ongeveer 70% van de ernstige lekken zijn geheugenfouten, zoals use-after-free: geheugen gebruiken dat al vrijgegeven is.

Eén, veiligheid: die lekken compileren niet meer. Twee, de overheid: CISA, het Amerikaanse agentschap voor cyberveiligheid, en de FBI vroegen makers van kritieke software om tegen 1 januari 2026 een plan te publiceren om C en C++ af te bouwen. Geen wet, wel een signaal. Drie, stap voor stap: lekken zitten vooral in nieuwe code, dus kwam nieuwe Android-code in Rust, van 76% geheugenfouten in 2019 naar minder dan 20% in 2025. Vier, AI: Microsoft mikt op één ontwikkelaar, één maand, een miljoen regels, maar dat is een doel. Bun ging wel echt met Claude van Zig naar Rust.

Geheugenveilig is niet correct: een rewrite moet alle gedrag behouden, en dat controleren is reverse engineering van je eigen software. De vier redenen moet je kunnen uitleggen.""",
["70% van ernstige lekken (Microsoft, Chrome) = geheugenfouten",
 "1. Veiligheid: lek compileert niet",
 "2. CISA/FBI: plan tegen 1/1/2026 (niet bindend)",
 "3. Stap voor stap: Rust praat met C; lekken zitten in nieuwe code → Android 76% → <20%",
 "4. AI maakt het goedkoop: Microsoft '1 million lines' (onderzoek), Bun",
 "Maar: geheugenveilig ≠ correct; gedrag behouden",
 "Examen: vier redenen voor de trend naar Rust",
 "→ Case: wie herschrijft er al?"], kern=True,
    bron='MSRC (07/2019); Chromium Security; CISA/FBI Product Security Bad Practices v2 (01/2025); Google Security Blog (13/11/2025); The Register (24/12/2025)'))

A.append(slide('case-herschrijven', 'Wie herschrijft er al?',
    tijdlijn([('2017', 'Firefox: de CSS-engine Stylo in Rust'),
              ('2021', 'Android: nieuwe systeemcode in Rust'),
              ('2022', 'Linux 6.1: de eerste Rust-code in de kernel'),
              ('2023', 'Windows: een deel van de kernel (GDI) in Rust'),
              ('2025', 'Ubuntu 25.10: `sudo` en basiscommando\'s in Rust. Linux: "niet langer experimenteel"'),
              ('2026', 'Bun van Zig naar Rust; klonen van Adobe-software in Rust')], 25)
    + row(groen('Het werkt', 'Android: per regel code **1000 keer minder** geheugenlekken in Rust dan in C/C++. Rust-wijzigingen worden ook 4 keer minder vaak teruggedraaid.', size=28),
          rood('Niet altijd Rust', 'TypeScript zette zijn compiler in 2025 over naar **Go**: de code leek beter op Go, en een garbage collector was geen probleem. Resultaat: ongeveer 10 keer sneller.', size=28),
          card('Terug naar deze les', 'Een rewrite naar Rust levert **machinecode**. Die is veel moeilijker terug te lezen dan Java of C#. Dat zien we in deel 3.', size=28), gap=28, align='stretch'),
"""Wie herschrijft al? In 2017 Mozilla de CSS-engine van Firefox, het deel dat de opmaak van een webpagina berekent, in 2021 Android zijn nieuwe systeemcode, eind 2022 de eerste Rust in Linux 6.1, in 2023 GDI in de Windows-kernel, het deel dat op het scherm tekent. In 2025 verving Ubuntu sudo, het commando om iets als beheerder uit te voeren, en basiscommando's, en in december 2025 was Rust in de Linux-kernel geen experiment meer. In 2026 volgden Bun en de Adobe-klonen.

Het werkt: Rust in Android heeft per regel ongeveer 1000 keer minder geheugenlekken, en wijzigingen worden 4 keer minder vaak teruggedraaid. Maar niet altijd Rust: het TypeScript-team koos in 2025 voor Go en werd ongeveer 10 keer sneller. Kies de taal die bij het probleem past.

Al die rewrites leveren machinecode op: van Java of C# naar Rust maakt een programma veel moeilijker terug te lezen. Waarom, zien we in deel drie.""",
["Firefox 2017 · Android 2021 · Linux 2022 · Windows 2023 · Ubuntu 2025 · Bun 2026",
 "Linux 12/2025: Rust niet langer experimenteel",
 "Android: 1000× minder geheugenlekken per regel, 4× minder rollbacks",
 "TypeScript koos Go: kies wat past",
 "Rewrite naar Rust = machinecode = moeilijker te reversen",
 "→ Wat doet de compiler met je code?"],
    bron='Google Security Blog (13/11/2025); LWN (12/2025); Microsoft TypeScript blog (11/03/2025); omgubuntu.co.uk (10/2025)', case='Rust'))

A.append(slide('kb-compiler', 'Wat doet de compiler met je code?',
    flow(card('Jouw Rust-code', 'Namen, types, ownership', size=29),
         card('Controleren', 'Types en ownership kloppen?', size=29),
         card('Optimaliseren', 'Sneller en kleiner herschrijven', size=29),
         card('Machinecode', 'Enkel instructies en getallen', size=29))
    + h3('Drie dingen gebeuren onderweg', 36)
    + row(card('Kopiëren', '**Generics**: één functie voor elk type wordt een **aparte kopie** per type. Eén koekjesvorm, veel koekjes.', size=30),
          card('Verdwijnen', '**Inlining**: een kleine functie wordt **ingevuld** waar ze gebruikt wordt. De functie zelf bestaat niet meer.', size=30),
          card('Toevoegen', '**Panics**: de compiler voegt **controles** toe die je nooit schreef, zoals "valt deze index binnen de lijst?"', size=30), gap=28, align='stretch')
    + rood('Gevolg', 'Wat in de binary (het gecompileerde bestand) zit, lijkt **niet** op wat je schreef: meer code, andere vorm, geen namen van types.', size=31, flex='none'),
"""De compiler controleert eerst of alles klopt, optimaliseert dan zodat het sneller en kleiner wordt met hetzelfde resultaat, en levert machinecode voor één soort processor.

Onderweg gebeuren drie dingen. Kopiëren: een generieke functie grootste voor gehele getallen, kommagetallen en letters wordt drie kopieën, één koekjesvorm, veel koekjes. Verdwijnen: bij inlining wordt een kleine functie ingevuld waar je ze oproept en bestaat ze daarna niet meer. Toevoegen: Rust controleert bij elke lijsttoegang de index, en loopt het fout, dan volgt een panic, een exception die niemand opvangt.

Het gecompileerde bestand, de binary, lijkt dus niet meer op wat je schreef: meer code, een andere vorm, geen typenamen. Generics, inlining en panic in je eigen woorden uitleggen: dat moet je kunnen.""",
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
"""Een binary bevat vaak symbolen: naamkaartjes zoals hier begint bereken_korting. De processor heeft ze niet nodig. Maar voor een debugger, de tool waarmee je een programma pauzeert en in het geheugen kijkt zoals in je IDE, voor een crashrapport en voor een reverse engineer zijn ze goud waard.

Strip haalt ze weg, zoals de naambordjes van alle deuren. De kamers blijven, maar je zoekt zelf welke de keuken is.

In ons Rust-voorbeeld gingen de symbolen van 881 naar 72, en bereken_korting vind je niet meer. Maar de machinecode bleef 221.436 bytes, tot op de byte gelijk. Strip verandert geen instructie.

Tip: Rust stript standaard niet, ook niet bij een release-build. Zet in Cargo.toml strip = "symbols". Wat verwijdert strip wel en wat niet? Dat moet je kunnen uitleggen.""",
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
"""Wat als je één bestand vergeet? Diablo is een Blizzard-klassieker uit 1996, de broncode werd nooit vrijgegeven. Maar op de Japanse PlayStation-versie uit 1998 stond per ongeluk een debugbestand. Dat is een apart bestand met de symbolen, zodat een debugger namen kan tonen: hier alle namen van bestanden, functies, structuren en variabelen.

Namen en types raden kost maanden, hier kon je ze opzoeken. Met dat woordenboek verscheen in 2018 Devilution: broncode die met de oude compiler exact de originele Diablo oplevert. Via DevilutionX draait Diablo nu op Linux, macOS, telefoons en consoles. Links een gevecht met de Butcher.

De les: één vergeten debugbestand maakt al je strippen ongedaan. Bij een webapp is dat bijvoorbeeld een source map. JavaScript wordt vaak geminificeerd: namen ingekort en spaties weggehaald, zodat het bestand kleiner is. Een source map koppelt die geminificeerde code terug aan je originele bestanden. Controleer altijd wat je echt levert.""",
["1998: Japanse PlayStation-Diablo bevat per ongeluk een bestand met alle namen",
 "2018: Devilution, broncode die exact Diablo oplevert; DevilutionX draait overal",
 "Namen raden kost maanden; hier lagen ze klaar",
 "Les: geen debugbestanden of source maps meeleveren",
 "→ Deel 2: wat is reverse engineering?"],
    bron='github.com/diasurgical/devilution (README); DevilutionX-releases; afbeelding: devilutionx.com', case='Games'))

# ------------ deel 2: wat is RE ------------
A.append(divider('div-re', 'Deel 2', 'Wat is reverse engineering?', 'Hoe ga je van een programma naar begrip?',
"""Deel twee: wat is reverse engineering precies?

We bekijken de definitie en waarom het nuttig is, en daarna hoe je te werk gaat: met welk gereedschap en in welke stappen. Begrippen als machinecode, assembly en debugger leggen we rustig uit.""",
["Definitie, twee soorten gereedschap, aanpak",
 "→ Definitie"]))

A.append(slide('kb-re', 'Wat is reverse engineering?',
    p('**Reverse engineering**: een afgewerkt product onderzoeken om te begrijpen **hoe het werkt**.', 40)
    + row(col(h3('Legitieme redenen'),
              ul(['**Malware** analyseren', '**Lekken** vinden, ook in je eigen software', 'Een update vergelijken: wat werd er **gerepareerd**?', '**Samenwerken** met een gesloten formaat of protocol', 'Oude software **bewaren** als de maker ermee stopt'], size=34)),
          col(h3('Ook misbruik'),
              ul(['Licenties en kopieerbeveiliging kraken', 'Cheats voor online games', 'Een product namaken'], size=34)), gap=56)
    + p('Het doel is **begrip**, niet de broncode terugkrijgen.', 36, ROOD),
"""De definitie: reverse engineering is een afgewerkt product onderzoeken om te begrijpen hoe het werkt. Bij software heb je enkel het programma, niet de broncode.

Links legitieme redenen: malware analyseren, lekken vinden, ook in je eigen software, een update vergelijken met de vorige versie, samenwerken met een gesloten formaat of protocol, en oude software bewaren als de maker stopt. Meer daarover op de volgende slide.

Rechts het misbruik. Licenties en kopieerbeveiliging kraken: de controle verwijderen of omzeilen, zodat het programma werkt zonder dat je betaalt. Het resultaat heet een crack. Verder cheats bouwen en een product namaken. Hetzelfde gereedschap, een ander doel, daarom eindigen we met wat mag.

De rode zin: het doel is begrijpen, niet de originele broncode terugkrijgen, want die krijg je bijna nooit. Voor het examen: de definitie en drie legitieme redenen.""",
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
"""Het meeste reverse-engineeringwerk is legaal en nuttig. Beveiligen: een antivirusbedrijf moet nieuwe malware begrijpen, en wie een lek eerst vindt, laat het herstellen. Laten samenwerken: LibreOffice opent Word-bestanden omdat mensen het formaat ontrafelden voor Microsoft het documenteerde, en Linux praat met Windows-netwerkschijven dankzij Samba, een open-sourceprogramma dat de bestandsdeling van Windows nabouwt.

Bewaren als een maker stopt: Flash, oude games, bedrijfssoftware. Herstellen: in Europa mag je een programma dat je rechtmatig hebt decompileren om een fout te verbeteren. Decompileren is machinecode terugvertalen naar leesbare code; hoe dat gaat, zien we zo. Dat besliste het Europees Hof in 2021 in een Belgische zaak: Selor, het toenmalige selectiebureau van de Belgische overheid, had software van een leverancier gedecompileerd, en dat mocht.

Controleren: welke gegevens stuurt een app door, bedriegt een auto bij de uitlaattest? En leren.

Het is ook een beroep: malware-analisten, pentesters die betaald worden om in te breken, en bug bounties voor wie een lek netjes meldt. De legale doelen met een voorbeeld: examenstof.""",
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
"""Drie verhalen. WannaCry, mei 2017: ransomware, malware die je bestanden versleutelt en losgeld vraagt, op meer dan 200.000 computers in 150 landen, met uitgestelde operaties in Britse ziekenhuizen. Marcus Hutchins zag in de code een onbestaand webadres, registreerde het voor ongeveer 10 dollar, en de malware stopte. Dat adres werkte als kill switch, een ingebouwde noodknop: bestond het adres, dan stopte de malware.

Dieselgate: in 2014 maten Amerikaanse onderzoekers dat Volkswagen-diesels op de weg veel meer uitstootten dan in het labo, black-box, zonder in de software te kijken. In 2015 gaf Volkswagen bedrog toe voor ongeveer 11 miljoen auto's, en later vonden onderzoekers de code die een testbank herkent.

Samba: begin jaren negentig bouwde Andrew Tridgell zonder documentatie Windows-bestandsdeling na door het netwerkverkeer pakket per pakket te bekijken. Vandaag zit het in bijna elke NAS, een netwerkschijf thuis of op kantoor.

Hetzelfde gereedschap als een cracker, met een ander doel.""",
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
"""Lees de tabel van onder naar boven. Onderaan machinecode: bytes van 0 tot 255, in hexadecimaal, het zestientallig stelsel met 0 tot 9 en a tot f, twee tekens per byte. Daar kan geen mens vlot iets mee.

Een disassembler vertaalt die bytes één op één naar assembly: dezelfde instructies, maar als korte woorden die een mens kan lezen. Cmp is compare: vergelijk w9 met 100, en w9 is een register, een vakje in de processor zelf. Betrouwbaar, maar heel laag niveau.

Een decompiler maakt er pseudocode van die op C lijkt. Klant werd arg0, het veld punten gewoon plaats twee, en groter dan 100 werd kleiner dan of gelijk aan 100, met de takken gewisseld. Hetzelfde gedrag, een andere vorm.

Een disassembler vertaalt, een decompiler reconstrueert en raadt namen, types en lussen. Pseudocode is nooit de originele broncode. Dat verschil moet je kunnen uitleggen.""",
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
"""Links static analysis: lezen zonder uitvoeren. Je ziet alles, ook zelden gebruikte code, en het is veilig, ook bij malware. Blinde vlek: versleutelde teksten en waarden die pas tijdens het draaien ontstaan. Voorbeeld: een verdachte bijlage lezen in plaats van openen, of AP-2026 dat leesbaar in ons bestand staat.

Rechts dynamic analysis: laten draaien en meekijken. Met een debugger zet je breakpoints, punten waar het programma pauzeert zodat je de waarden kan bekijken. Een profiler meet in welke functies een programma zijn tijd doorbrengt. Of je bekijkt de logs en het netwerkverkeer. Je ziet echte waarden, ook wat onderweg ontsleuteld wordt. Blinde vlek: enkel het pad dat loopt, en slimme malware houdt zich koest in een virtuele machine, een gesimuleerde computer waarin analisten malware veilig laten draaien. Voorbeeld: bij GTA Online toonde een profiler welke twee functies alle tijd opslokten.

Lezen geeft een vermoeden, draaien toetst het. Voor het examen: voor- en nadelen van beide, met een voorbeeld. Op de volgende slide: versleutelde gegevens.""",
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
"""Stel dat je de kortingscode versleutelt. Om te vergelijken moet het programma ze ontsleutelen, dus zit de sleutel in het programma. Dan staat AP-2026 in het werkgeheugen: pauzeer met een debugger of maak een geheugendump, een kopie van het werkgeheugen in een bestand, vaak met de sleutel erbij.

Zinloos? Nee, het hangt af van wie de sleutel heeft. Links veilig: BitLocker of FileVault, de schijfversleuteling van Windows en macOS, met de sleutel uit je wachtwoord of een beveiligingschip. Een laptopdief ziet onzin, net als de cloudaanbieder bij bestanden die je zelf versleutelt. Rechts niet veilig: de aanvaller draait het programma zelf, dus de sleutel zit in de app, bij een kortingscode, API-sleutel of kopieerbeveiliging. Je koopt enkel tijd, het probleem van Denuvo.

Encryptie beschermt tegen wie de sleutel niet heeft, en wie het programma draait, heeft hem. Laat dus de server beslissen. Wanneer helpt versleutelen wel en wanneer niet? Dat moet je kunnen uitleggen.""",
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
"""Hoe pak je zo'n onderzoek aan? In vier stappen. Eén, verkennen: wat voor bestand is het, welke teksten staan er leesbaar in, welke bibliotheken zitten erin? Een paar minuten werk dat vaak verrassend veel oplevert.

Twee, zoeken: volg een spoor, zoals een foutmelding, een tekst of een netwerkverzoek, en kijk waar die gebruikt wordt. Drie, begrijpen: lees dat stukje, geef functies een zinvolle naam, zoals controleer_code, en vorm een vermoeden. Vier, toetsen: laat het draaien, verander iets en kijk wat er gebeurt.

In ons voorbeeld is stap één meteen raak: AP-2026 staat leesbaar in het C-programma.

Een goede gewoonte: noteer bij elke bewering of je het gezien, afgeleid of gegokt hebt. Dat komt terug bij de AI-agents. De vier stappen moet je kennen.""",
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
"""Een echt verhaal met die vier stappen. Begin 2021 duurde het laden van GTA Online al jaren ongeveer 6 minuten, en één speler wou weten waarom.

Verkennen: één processorkern stond op 100%, de game rekende dus en wachtte niet. Zoeken: een profiler wees twee functies aan. Begrijpen: de game laadde zo'n 63.000 items uit een tekstbestand van 10 megabyte, liep bij elk item opnieuw door de resterende tekst en vergeleek elk nieuw item met alle vorige. Kwadratisch: dubbel zoveel items, vier keer zoveel werk.

Toetsen: met twee snelle functies zakte de laadtijd naar 1 minuut 50, 69% korter. Rockstar betaalde 10.000 dollar en repareerde het zelf. Een buitenstaander vond zonder broncode een fout die het bedrijf jaren gemist had.""",
["Verkennen: één kern op 100% tijdens het laden",
 "Zoeken: profiler wijst twee functies aan",
 "Begrijpen: 63.000 items, telkens de hele tekst opnieuw doorlopen",
 "Toetsen: vervangen → 1 min 50 s (−69%)",
 "Rockstar: $10.000 en zelf gerepareerd",
 "→ Deel 3: waarom is het moeilijk?"],
    bron='nee.lv, "How I cut GTA Online loading times by 70%" (28/02/2021); Game Developer (15/03/2021)', case='Games'))

# ------------ deel 3: waarom moeilijk ------------
A.append(divider('div-moeilijk', 'Deel 3', 'Waarom is het moeilijk?', 'En waarom is een C#-programma bijna open en een Rust-programma niet?',
"""Deel drie. Als de geheime code gewoon leesbaar in het C-programma staat, waarom noemen we reverse engineering dan moeilijk? En waarom is een C#-programma bijna open, en een Rust-programma niet?

We kijken wat er verloren gaat bij het compileren, en waarom sommige talen zoveel meer prijsgeven dan andere.""",
["Wat gaat er verloren bij compileren?",
 "Waarom verschillen talen zo?",
 "→ Informatie weggooien"]))

A.append(slide('kb-verlies', 'Compileren is informatie weggooien',
    row(lijstkaart('Verdwijnt', ['**Namen** van variabelen en functies', '**Types** en structuren', '**Commentaar**', 'Waar een functie begint en eindigt', 'Abstracties: klassen, generics, ownership'], 'rood', 33),
        lijstkaart('Blijft', ['Het **gedrag**', '**Getallen** (100, 10, 25)', '**Teksten**, tenzij verborgen', 'Aanroepen naar het besturingssysteem: bestanden, netwerk'], 'groen', 33), gap=40, align='stretch')
    + p('Een decompiler vindt dus **een** programma dat hetzelfde doet, nooit **het** programma dat jij schreef.', 36, ROOD),
"""Dit is de kern: compileren gooit informatie weg. Links wat verdwijnt: namen van variabelen en functies, types en structuren, commentaar, vaak zelfs waar een functie begint en eindigt, en abstracties zoals klassen, generics en ownership.

Rechts wat blijft: het gedrag, getallen zoals 100, 10 en 25, teksten tenzij iemand ze bewust verbergt, en aanroepen naar het besturingssysteem, zoals een bestand openen of een netwerkverbinding maken.

Zoals een taart: je proeft wat erin zit en schrijft een recept voor dezelfde taart, maar de notities in de kantlijn van het origineel krijg je nooit terug. Een decompiler vindt een programma dat hetzelfde doet, nooit het jouwe, want oneindig veel broncodes geven hetzelfde gedrag. Wat verdwijnt en wat blijft, met voorbeelden: dat moet je kunnen uitleggen.""",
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
"""Kan je toch het originele programma terugvinden? Bijna, met matching decompilation: broncode schrijven die na het compileren exact dezelfde bytes oplevert als het origineel. Het bekendste voorbeeld is Super Mario 64. Fans, of soms een AI, schrijven C-code voor één functie en compileren die met de originele compiler uit 1996 en dezelfde instellingen. Zijn de bytes exact gelijk, dan de volgende functie, anders herschrijven. De compiler is de scheidsrechter, duizenden functies lang.

Het lukte omdat Nintendo de eerste versies zonder optimalisatie compileerde, dus de machinecode leek nog sterk op de broncode.

Het resultaat is exact dezelfde game, maar niet het programma: namen en commentaar zijn verzonnen. In mei 2020 liet Nintendo de pc-port offline halen, een versie voor de pc die fans met die broncode hadden gemaakt, maar de broncode bleef, want bouwen vraagt je eigen exemplaar van de game. Deze aanpak komt terug bij de AI-agents.""",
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
"""Niveau 1 is bijna open: Java, Kotlin en C# leveren bytecode met de namen van klassen, methodes en velden, en Python en JavaScript lever je vaak als broncode. Op niveau 2 heten de namen a, b en c, zoals bij geminificeerde JavaScript en veel Android-apps, maar structuur en teksten blijven.

Niveau 3: Go, Swift, Unity-games en WebAssembly leveren machinecode, maar de runtime houdt namen bij, bijvoorbeeld voor foutmeldingen. Niveau 4 is C en C++ zonder symbolen. Niveau 5 is gestripte Rust, door kopieën, inlining en extra controles. Niveau 6: de code is omgezet naar een eigen, geheime instructieset. Een instructieset is de verzameling opdrachten die een processor begrijpt. Hier verzint de beschermer een eigen processor die niet bestaat, en enkel een meegeleverde interpreter begrijpt die opdrachten. Zo werken Denuvo en VMProtect, twee commerciële beschermingen. Meer daarover in deel vier.

De les in het rood: niet de taal telt, maar wat je levert, bytecode met namen of kale machinecode. Een taal op de ladder plaatsen en uitleggen waarom, dat moet je kunnen.""",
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
"""Een voorbeeld van niveau 1 en 2: Minecraft. De Java Edition werd vanaf 2009 geleverd met verborgen namen: a, b en c. Maar Java-bytecode bewaart structuur, types en teksten, dus de community las alles en raadde de namen zelf, bij elke versie opnieuw.

In 2019 gaf Mojang de echte namen vrij onder een beperkte licentie, en sinds december 2025 zijn ze helemaal niet meer verborgen. Waarom? De enorme modding-community, fans die uitbreidingen of mods voor het spel maken, moest bij elke update opnieuw raden. Het verbergen kostte meer dan het opbracht.

Rechts in het rood: leesbaar is niet hetzelfde als open source. De licentie bleef dezelfde. Je mag de code lezen, maar niet zomaar kopiëren.""",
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
"""Waarom staat Rust zo hoog? Uit onze proef: de kortingsfunctie in C is 180 bytes machinecode, in Rust 221.436 bytes, meer dan 1.200 keer zoveel.

Links de oorzaken: alles in één bestand, ook de standaardbibliotheek, de compiler maakt kopieën, vult functies in en voegt controles toe, en teksten worden in stukjes vergeleken, waardoor je AP-2026 niet als geheel terugvindt. Een naald in een hooiberg, in stukken geknipt.

Rechts wat Rust verraadt: panic-meldingen met bronbestandsnamen, de namen van crates, vergelijkbaar met npm-pakketten, de compilerversie en herkenbare standaardbibliotheek. Microsoft bouwt die bibliotheken zelf, herkent ze in Rust-malware en streept ze weg, zodat de eigen code van de maker overblijft.

Twee oorzaken en twee dingen die het verraadt: die moet je kunnen geven.""",
["C: 180 bytes; Rust: 221.436 bytes (> 1.200×)",
 "Moeilijk: alles in één bestand, kopieën, extra controles, teksten in stukjes",
 "Verraadt: panic-meldingen, crates, compilerversie",
 "Microsoft: bibliotheken herkennen en wegstrepen",
 "Examen: twee oorzaken en twee verraders",
 "→ Deel 4: kan je je software beschermen?"], kern=True, bron='eigen proef, 30/11/2026; Microsoft Security Blog, RIFT (27/06/2025)'))
