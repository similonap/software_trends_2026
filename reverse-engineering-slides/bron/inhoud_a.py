"""Slides deel A: intro, Rust, reverse engineering, moeilijkheden, talen."""
from helpers import *

A = []
EIGEN2 = 'eigen proef, 01/12/2026 (macOS arm64, rustc 1.99.1); bron/voorbeelden'
EIGEN = 'eigen proef, 30/11/2026 (macOS arm64, rustc 1.99.1, clang 21); bron/voorbeelden'

A.append(cover(
"""Welkom bij deze les over reverse engineering: het onderzoeken van een afgewerkt programma om te begrijpen hoe het werkt, zonder de broncode.

De les heeft twee helften. In de eerste helft bouwen we de basis op. We beginnen verrassend genoeg met Rust, omdat dat een van de moeilijkste talen is om terug te lezen. Daarna bekijken we wat reverse engineering is, waarom het moeilijk is en welke talen gemakkelijk of moeilijk te decompileren zijn. In de tweede helft kijken we naar verdediging, waarom die altijd tekortschiet, naar de tools, en naar de trend van dit jaar: REA, Reverse Engineer Anything, waarmee een AI-agent al dat gereedschap bedient.

Om het concreet te houden, komen er doorheen de les cases uit de praktijk: games die fans byte per byte terug decompileerden, kopieerbeveiliging en cheats, en software van Adobe die blijft leven nadat Adobe ermee stopte.

De rode draad: compileren gooit informatie weg, maar nooit het gedrag. Wie genoeg tijd heeft, kan dat gedrag terugvinden. En AI maakt die tijd korter.

Slides met Kernbegrip rechtsboven zijn examenstof.""",
["Eerst de basis: Rust, reverse engineering, moeilijkheden, talen",
 "Daarna: verdediging, tooling, REA, AI-agents, wet",
 "Rode draad: compileren gooit informatie weg, maar nooit het gedrag",
 "Kernbegrip rechtsboven = examenstof",
 "→ Het plan van de les"]))

A.append(slide('agenda', 'Agenda',
    ul(['De basis van Rust',
        'Wat is reverse engineering?',
        'De moeilijkheden: wat gaat er verloren?',
        'Welke talen zijn gemakkelijk, welke moeilijk?',
        'Wat kan je ertegen doen?',
        'Waarom is het zo moeilijk tegen te gaan?',
        'De klassieke tooling',
        'Trend: REA, reverse engineer anything',
        'Trend: AI-agents als reverse engineers',
        'Trend: black-box reverse engineering met AI',
        'Wet, ethiek en conclusie'], size=35)
    + spacer()
    + '<p style="font-size:32px;line-height:1.4;color:#595959">Slides met <span style="color:#C00000">Kernbegrip</span> rechtsboven bevatten definities die je moet kennen en kunnen uitleggen (examenstof). Slides met een blauw label <span style="color:#FFFFFF;background:#1F3864;padding:0 10px;font-weight:700">CASE</span> tonen een begrip in de praktijk: games en Adobe.</p>',
"""Dit is het plan. De eerste vier punten zijn de basis. Je hoeft geen Rust, C of assembly te kennen: alles wat we nodig hebben, wordt uitgelegd.

Punten vijf en zes gaan over bescherming. Wat kan je doen om je programma te beschermen, en waarom lukt dat nooit volledig? Punt zeven is een overzicht van de gereedschapskist.

Tussendoor zie je telkens cases uit de praktijk, vooral uit games en uit software van Adobe, met een blauw label. Na deel zes volgt een praktijkblok over GTA VI, de console-exclusive die fans naar de pc probeerden te halen. Na de tooling volgt een kort praktijkdeel over Adobe-software die zijn maker overleefde.

Dan de drie trends. REA verbindt AI-agents met die gereedschapskist. We kijken hoe het vanbinnen werkt, wat het allemaal kan en wat onafhankelijke metingen erover zeggen. Daarna bekijken we wat onderzoek zegt over AI-agents in het algemeen. De derde trend draait het om: programma's nabouwen zonder erin te kijken, met PhotoCraft, een Photoshop-kloon van AI-agents, als case. We sluiten af met wat wettelijk mag.""",
["Punten 1–4 basis; 5–6 bescherming; 7 tools; 8–10 trends; 11 wet",
 "Blauw CASE-label: praktijkvoorbeelden uit games en Adobe, overslaan kan",
 "Geen voorkennis van Rust, C of assembly nodig",
 "→ Het voorbeeld dat de hele les terugkomt"]))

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
                'Wie de code `AP-2026` kent: **25%** extra',
                'Geschreven in C, Rust, Java, C# en Python'], size=34),
            rood('De vraag van deze les', 'Kan iemand met **enkel het gecompileerde bestand** deze regels en deze code terugvinden?', size=34)), gap=56),
"""De hele les gebruiken we één klein programma. Een winkel geeft korting volgens twee regels. We lezen de code van boven naar onder.

Regel 1 en 2, de functie. Ze heet bereken_korting en geeft een int terug, een geheel getal: het kortingspercentage. Ze krijgt twee dingen binnen. Klant met een sterretje is een pointer: niet de klant zelf, maar het adres waar de klant in het geheugen staat. Een klant bestaat uit een naam en een aantal punten. const betekent dat de functie de klant niet mag wijzigen. De tweede parameter is de code. In C is tekst een pointer naar het eerste teken, en de tekst eindigt op een byte met waarde nul. Dat wordt later belangrijk, want Rust doet dat anders.

int korting is nul: we beginnen zonder korting.

De eerste if: klant pijltje punten. Het pijltje betekent: ga naar het adres van de klant en neem daar het veld punten. Is dat groter dan 100, dan komt er 10 bij. Let op: groter dan. Wie exact 100 punten heeft, krijgt niets.

De tweede if: in C kan je tekst niet vergelijken met twee gelijkheidstekens, want dan vergelijk je de adressen. Daarvoor dient strcmp, string compare. Die vergelijkt teken per teken en geeft nul terug als beide teksten gelijk zijn. Is-gelijk-aan nul betekent hier dus: de code klopt. Dan komt er 25 bij.

return geeft het resultaat terug. Er zijn dus vier mogelijke uitkomsten: 0, 10, 25 of 35. Noor, met 150 punten en de juiste code, krijgt 35.

Het volledige programma, met struct en main, krijg je met de knop Kopieer programma. Compileer het met clang korting.c -o korting en start het met ./korting 150 AP-2026.

Ga nu na wat hier gevoelig is: de grens 100, de bedragen 10 en 25, en de tekst AP-2026. Kan iemand die enkel het gecompileerde bestand heeft, die vier dingen terugvinden? Hetzelfde programma bestaat ook in Rust, Java, C# en Python. Vraag aan de zaal: welke versie verbergt de code het best? Eén klein programma op één platform is een illustratie en geen wet.""",
["Parameters: pointer naar Klant (naam, punten) en pointer naar tekst (eindigt op nulbyte)",
 "klant->punten: volg het adres, neem het veld; > 100 (niet >=) → +10",
 "strcmp geeft 0 bij gelijke tekst → +25; uitkomsten 0, 10, 25 of 35",
 "Demo: Kopieer programma → clang korting.c -o korting → ./korting 150 AP-2026",
 "→ Eerst: waar kom je reverse engineering in het echt tegen?"], bron=EIGEN))

# ------------ Rust ------------
A.append(divider('div-rust', 'Deel 1', 'De basis van Rust', 'Wat belooft Rust, en wat doet de compiler ermee?',
"""Waarom beginnen we met Rust? Omdat het een moeilijk geval is voor reverse engineers. Om te begrijpen waarom een Rust-binary zo moeilijk leest, moet je weten welke taalbegrippen de compiler moest vertalen.

We overlopen de kern: ownership, borrowing, Option en Result, generics en panics. Bij elk begrip stellen we dezelfde vraag: wat blijft ervan over in het gecompileerde bestand?""",
["Waarom Rust eerst? Moeilijk geval voor reverse engineers",
 "Bij elk begrip: wat blijft ervan over in de binary?",
 "→ Wat is Rust?"]))

A.append(slide('kb-rust', 'Wat is Rust?',
    p('**Rust** is een gecompileerde systeemtaal die **memory safety** garandeert **zonder garbage collector**.', 38)
    + tabel(['', 'C / C++', 'Java / C#', 'Rust'],
            [['Wie ruimt geheugen op?', 'De programmeur', 'Garbage collector, tijdens het draaien', 'De **compiler** voegt het opruimen toe'],
             ['Fout geheugengebruik', 'Compileert meestal gewoon', 'Voorkomen door de runtime', '**Compile error** (in veilige code)'],
             ['Runtime nodig?', 'Nee (wel libc)', 'Ja (JVM, CLR)', 'Nee (std wordt meegelinkt)'],
             ['Wat lever je?', 'Machinecode', 'Bytecode + metadata', 'Machinecode']], [22, 22, 28, 28], 31),
"""Rust is een gecompileerde taal, zoals C en C++, met één grote belofte: memory safety zonder garbage collector.

In C beheer je het geheugen zelf. Vergeet je het vrij te geven, dan heb je een lek. Gebruik je het nog na het vrijgeven, dan heb je een beveiligingsprobleem. In Java en C# lost een garbage collector dat op tijdens het draaien, maar daarvoor heb je een runtime nodig. Rust kiest een derde weg: de compiler controleert vooraf wie eigenaar is van welk stuk geheugen, en voegt zelf de opruimcode toe.

De laatste rij is voor ons het belangrijkst. Java en C# leveren bytecode met metadata. C en Rust leveren machinecode. Dat verschil bepaalt straks hoe gemakkelijk iemand je programma kan teruglezen.""",
["Gecompileerde systeemtaal: memory-safe zonder garbage collector",
 "C: zelf beheren; Java/C#: GC; Rust: de compiler controleert en voegt opruimen toe",
 "Laatste rij is de sleutel: bytecode + metadata versus machinecode",
 "Examen: de drie manieren van geheugenbeheer vergelijken",
 "→ Ownership"], kern=True, bron='doc.rust-lang.org/book'))

A.append(slide('kb-ownership', 'Ownership en borrowing',
    row(col(h3('Ownership: één owner'),
            code('''fn main() {
    let a = String::from("Noor");
    let b = a;        // move: b is owner
    println!("{a}");  // compile error E0382
}''', 'rust', 27),
            ul(['Elke waarde heeft **precies één owner**', 'Owner weg = waarde opgeruimd (*drop*)'], size=32)),
        col(h3('Borrowing: lenen'),
            code('''fn main() {
    let mut c = String::from("Noor");
    let lees = &c;          // immutable
    println!("{lees}");
    let schrijf = &mut c;   // mutable
    schrijf.push('!');
}''', 'rust', 27),
            ul(['**Veel lezers** (`&`, immutable) of **één schrijver** (`&mut`, mutable)', 'De **borrow checker** bewaakt dat', '**Lifetime**: hoe lang een reference geldig is'], size=32)), gap=56)
    + rood('Wat blijft er over in de binary?', 'Ownership, borrowing en lifetimes: **niets**. Een `&Klant` is gewoon een adres. Enkel het **automatische opruimen** is zichtbaar.', size=32, flex='none'),
"""Het hart van Rust is ownership. Elke waarde heeft precies één owner. We bekijken eerst het linkse programma, dat bewust niet compileert.

Regel 1: fn main is het startpunt van elk Rust-programma.

Regel 2: let a maakt een variabele. String::from maakt een String met de tekst Noor. Een String bestaat uit twee delen. In a zelf zitten drie getallen: het adres van de tekst, de lengte en de capaciteit. De letters zelf staan ergens anders, op de heap. a is de owner van dat heapgeheugen.

Regel 3: let b is a. In Java of Python zouden a en b nu naar hetzelfde object wijzen. In Rust verhuist de ownership van a naar b. Dat heet een move. De letters worden niet gekopieerd, enkel de drie getallen. Vanaf hier is a ongeldig.

Regel 4 wil a afdrukken. De compiler weigert met fout E0382, borrow of moved value. Waarom zo streng? Stel dat a en b allebei owner waren. Op het einde van main zouden ze allebei dezelfde tekst willen vrijgeven. Dat is een double free, in C een klassiek beveiligingslek. Met één owner kan dat niet.

Hoe los je het op? Schrijf let b is a.clone(), dan maak je een echte kopie. Of druk b af in plaats van a. Bij een gewoon getal, let x is 5 en let y is x, is er geen probleem: kleine types zoals i32 worden gekopieerd.

Bij de sluitende accolade verdwijnt de owner en voegt de compiler automatisch opruimcode toe. Dat heet drop.

Nu rechts: lenen. let mut c: mut betekent dat je c mag wijzigen, want standaard zijn variabelen in Rust immutable. Met &c leen je c om te lezen: lees is een reference, geen owner. We drukken lees af, en daarmee is die borrow klaar. Met &mut c leen je om te schrijven, en schrijf.push plakt een uitroepteken achteraan. c zelf blijft al die tijd de owner.

De regel: veel lezers of één schrijver, nooit allebei tegelijk. Denk aan een document: iedereen mag samen lezen, maar wie schrijft, moet alleen zijn. De borrow checker controleert dat bij het compileren. Een lifetime is de periode waarin een reference geldig is.

Wat blijft daarvan over in het gecompileerde bestand? Niets. De controles zijn bewijzen voor de compiler en verdwijnen daarna. &c en &mut c worden allebei een gewoon adres: je kan ze in de binary niet meer onderscheiden. Enkel de opruimcode van drop blijft zichtbaar.""",
["Links: String = adres + lengte + capaciteit; letters op de heap",
 "let b = a verhuist de ownership (move); a afdrukken → E0382",
 "Waarom: anders double free. Oplossing: a.clone() of b afdrukken; i32 wordt gekopieerd",
 "Rechts: mut = wijzigbaar; &c leest, &mut c schrijft, c blijft owner",
 "Binary: & en &mut zijn allebei gewoon een adres",
 "Examen: uitleggen wat ownership en borrowing zijn en wat ervan overblijft",
 "→ Borrowing in actie"], kern=True))

A.append(slide('kb-borrow', 'Borrowing in actie: hoe het echt werkt',
    row(col(code('''fn main() {
    let mut s = String::from("Noor");

    let r1 = &s;
    let r2 = &s;            // ✅ meerdere lezers mogen
    println!("{r1} {r2}");  // laatste gebruik r1, r2

    let w = &mut s;         // ✅ mag: lezers zijn klaar
    w.push_str(" Peeters");

    let r3 = &s;
    let w2 = &mut s;        // ❌ E0502: r3 nog nodig
    println!("{r3}");
}''', 'rust', 27), flex='1.45'),
        col(ul(['Een borrow duurt tot zijn **laatste gebruik**, niet tot het einde van het blok',
                '`r1` en `r2` zijn klaar: `w` **mag**',
                '`r3` wordt **daarna** nog gelezen: `w2` **mag niet**'], size=31),
            rood('E0502', 'cannot borrow `s` as mutable because it is also borrowed as immutable', size=30),
            groen('Probeer zelf', 'Haal de laatste `println!` weg: het **compileert**.', size=30)), gap=44),
"""Dit voorbeeld toont hoe de regel echt werkt. Ga regel per regel en vraag telkens aan de zaal: wie leent er op dit moment?

let mut s: s is owner van de tekst Noor. mut is nodig omdat we straks een mutable borrow willen. Zonder mut geeft &mut s al een fout.

let r1 is &s: de eerste lezer. let r2 is &s: de tweede lezer. Stand nu: twee lezers, nul schrijvers. Dat mag, want wie enkel leest, kan niets stukmaken.

println met r1 en r2 tussen accolades: hun waarden worden in de tekst ingevuld. Het programma drukt Noor Noor af. Dit is de laatste regel waar r1 en r2 voorkomen. Voor de compiler eindigen beide borrows hier. Stand: nul lezers, nul schrijvers.

let w is &mut s: een schrijver. Je zou denken dat dat niet mag, want r1 en r2 bestaan nog tot het einde van de functie. Toch mag het. Een borrow duurt tot zijn laatste gebruik, niet tot de accolade. Dat heet non-lexical lifetimes: de duur volgt het gebruik en niet de blokken in de tekst. Stand: één schrijver.

w.push_str plakt de tekst spatie Peeters achter Noor, via de mutable borrow. Vanaf nu bevat s de tekst Noor Peeters. Dit is het laatste gebruik van w, dus de schrijver is klaar. Stand: niemand.

let r3 is &s: opnieuw een lezer, dat mag. let w2 is &mut s: een schrijver. Kijk nu vooruit: op de volgende regel wordt r3 nog afgedrukt. De lezer is dus nog bezig. Een lezer én een schrijver tegelijk: fout E0502.

Waarom is dat gevaarlijk? Stel dat w2 een lange tekst zou toevoegen. Past die niet in het gereserveerde geheugen, dan verhuist de String naar een andere plaats en wordt de oude vrijgegeven. r3 zou dan wijzen naar geheugen dat niet meer van ons is. In C compileert dat gewoon en heb je een use-after-free, een van de meest misbruikte soorten lekken. Rust weigert het vooraf, ook al doet w2 hier toevallig niets.

De foutmelding wijst drie plaatsen aan: waar r3 leent, waar w2 wil lenen, en waar r3 later nog gebruikt wordt. Leer ze zo lezen.

Laat de zaal drie reparaties zoeken. Eén: haal de laatste println weg, dan is r3 meteen klaar. Twee: zet de println vóór w2. Drie: laat r3 een kopie zijn met s.clone(). In de eerste twee gevallen bepaalt de plaats van één regel of een andere regel geldig is.

De controle gebeurt op MIR, een intermediate representation van de compiler die we straks zien. In de binary blijft er niets van over.""",
["Tel mee: r1, r2 → 2 lezers; na println 0; w → 1 schrijver; na push_str 0",
 "Borrow eindigt bij laatste gebruik (non-lexical lifetimes), niet bij de accolade",
 "r3 leest, w2 schrijft, r3 wordt nog gelezen → E0502",
 "Waarom: push kan de String verhuizen → r3 wijst naar vrijgegeven geheugen (use-after-free)",
 "Drie reparaties: println weg, println vóór w2, of s.clone()",
 "Examen: kunnen aanduiden waar een borrow eindigt en waarom een regel mag of niet",
 "→ Option en Result"], kern=True, bron='zelf gecontroleerd met rustc 1.99.1'))

A.append(slide('kb-option', 'Enums: Option en Result',
    row(col(code('''struct Klant { punten: i32 }

// Al in Rust ingebouwd:
// enum Option<T> { None, Some(T) }
// enum Result<T, E> { Ok(T), Err(E) }

fn bereken_korting(klant: &Klant, code: Option<&str>)
        -> Result<i32, String> {
    let code = code.ok_or_else(|| "geen code".to_string())?;
    let mut korting = 0;
    if klant.punten > 100 { korting += 10; }
    if code == "AP-2026" { korting += 25; }
    Ok(korting)
}

fn main() {
    let noor = Klant { punten: 150 };
    println!("{:?}", bereken_korting(&noor, Some("AP-2026")));
    println!("{:?}", bereken_korting(&noor, None));
}''', 'rust', 23), flex='1.35'),
        col(ul(['Geen `null`, geen exceptions voor gewone fouten',
                '`Option`: **misschien** een waarde',
                '`Result`: **gelukt** of een **fout**',
                '`?`: is het een fout, stop en geef ze door',
                '`match`: elke variant verplicht behandelen'], size=33),
            rood('In de binary', 'Geen enum, wel een **discriminant** of **niche**: een waarde die toch niet kan voorkomen. `Option<&T>` met adres 0 betekent `None`.', size=31)), gap=48),
"""Dit is de Rust-versie van ons voorbeeld, als volledig programma dat je kan kopiëren en uitvoeren. We lezen het in vier stukken.

Stuk één, bovenaan: struct Klant met één veld, punten, van het type i32, een geheel getal van 32 bits. Om het kort te houden laten we de naam hier weg.

Stuk twee, de commentaarregels. Option en Result zitten al in Rust en hoef je niet zelf te schrijven. Een enum is een type met een vast aantal varianten. Option heeft er twee: None, er is niets, of Some met een waarde van type T erin. T is een type parameter: Option van een &str, Option van een i32, alles kan. Result heeft ook twee varianten: Ok met het resultaat, of Err met een fout van type E. Anders dan in Java kan je de fout niet stilletjes negeren: om aan de waarde te raken, moet je beide gevallen behandelen.

Stuk drie, de functie. klant is een &Klant: we lenen de klant om te lezen. code is een Option van &str: misschien heeft de klant een code ingegeven, misschien niet. Een &str is een geleend stuk tekst. Het pijltje geeft het returntype: ofwel Ok met een getal, ofwel Err met een foutmelding.

Dan de moeilijkste regel: let code is code.ok_or_else enzovoort, vraagteken. Splits ze in drie. ok_or_else zet een Option om in een Result. Was het Some, dan wordt het Ok met dezelfde waarde. Was het None, dan wordt het Err. De twee verticale strepen maken een closure, een functie zonder naam. Die wordt enkel uitgevoerd als er geen code is, en maakt de tekst geen code. Het vraagteken kijkt naar het resultaat. Is het Ok, dan haalt het de waarde eruit en gaan we verder. Is het Err, dan stopt de functie hier en geeft ze de fout terug. En let code opnieuw gebruiken heet shadowing: vanaf hier is code geen Option meer maar gewoon tekst.

De rest ken je: let mut korting omdat we ze wijzigen, en de twee voorwaarden. Let op: in Rust vergelijkt is-gelijk-aan wél de inhoud van de tekst. Onderaan staat Ok(korting) zonder puntkomma. De laatste uitdrukking zonder puntkomma is in Rust de return value.

Stuk vier, main. We maken noor met 150 punten. De eerste oproep geeft Some met de juiste code en drukt Ok(35) af. De tweede geeft None en drukt Err("geen code") af. Het vraagteken tussen accolades in println met dubbelpunt is de debugweergave, omdat een Result geen gewone tekstweergave heeft. Vraag vooraf aan de zaal wat er verschijnt.

Wat wordt dit in de binary? Een Option heeft normaal een extra getal nodig dat zegt welke variant het is: de discriminant. Een i32 is 4 bytes groot, een Option van i32 is 8 bytes. Maar een reference is 8 bytes, en een Option van een reference is ook 8 bytes. Een reference kan nooit adres nul zijn, dus adres nul betekent None. Dat heet een niche. Ons Result is even groot als een String alleen, 24 bytes: de compiler gebruikt een onmogelijke capaciteit, min één, om Ok aan te duiden. Dat zie je straks in de assembly terug. De decompiler ziet enkel een vergelijking met nul of min één. De betekenis is verdwenen.""",
["Option = None | Some(waarde); Result = Ok(resultaat) | Err(fout)",
 "ok_or_else: Some → Ok, None → Err; || … = closure, enkel uitgevoerd bij None",
 "? : Ok → waarde eruit, Err → functie stopt hier; let code opnieuw = shadowing",
 "Laatste regel zonder puntkomma = return value; {:?} = debugweergave",
 "Uitvoer: Ok(35) en Err(\"geen code\")",
 "Groottes: i32 4, Option<i32> 8; &T 8, Option<&T> 8 (niche); Result<i32, String> 24 = String",
 "Examen: Option/Result uitleggen en hoe ze in geheugen verdwijnen",
 "→ Wat doet de compiler met jouw functies?"], kern=True))

A.append(slide('kb-mono', 'Wat doet de compiler met jouw functies?',
    p('Je schrijft **functies**. De compiler bouwt **machinecode**. Drie dingen veranderen onderweg:', 38)
    + tabel(['', 'Jij schrijft', 'In de binary staat', 'Vergelijk met'],
            [['1. Generics', '**Eén** functie voor elk type', '**Meerdere** kopieën, één per type', 'Eén koekjesvorm, veel koekjes'],
             ['2. Inlining', '**Twee** functies', '**Eén** functie, samengesmolten', 'Een recept dat "maak de saus van p. 12" vervangt door de saus zelf'],
             ['3. Panics', '**Geen** foutcontrole', '**Wel** een controle en een foutmelding', 'Een vangnet dat de bouwer er zelf bij hangt']], [14, 24, 28, 34], 33)
    + rood('Waarom is dit belangrijk voor reverse engineering?', 'Generics **vermenigvuldigen** functies, inlining **wist** ze, panics **voegen code toe**. Wat je terugleest, lijkt niet meer op wat er geschreven werd.', size=34, flex='none')
    + p('We bekijken ze één voor één, telkens met een programma dat je zelf kan draaien.', 33, '#595959'),
"""Je schrijft functies, en je verwacht dat die functies ook in het gecompileerde bestand zitten. Dat is niet zo. De compiler verandert onderweg drie dingen. Op deze slide krijg je het idee, op de volgende drie telkens een voorbeeld.

Eén: generics. Je schrijft één functie die voor elk type werkt. De processor kent geen functies voor elk type. Dus maakt de compiler een aparte kopie per type dat je echt gebruikt. Denk aan een koekjesvorm: je hebt één vorm, maar er liggen straks meerdere koekjes op de plaat. De vorm zelf zit niet in de doos.

Twee: inlining. Een functie oproepen kost tijd: ernaartoe springen, waarden klaarzetten, terugspringen. Is de functie klein, dan zet de compiler haar inhoud rechtstreeks op de plaats van de oproep. Denk aan een recept waarin staat: maak de saus van bladzijde 12. Je kan ook gewoon de saus in het recept zelf schrijven. Bladzijde 12 heb je dan niet meer nodig.

Drie: panics. Vraag je het zesde element van een lijst met drie elementen, dan stopt Rust het programma in plaats van willekeurig geheugen te lezen. Die controle heb jij niet geschreven. De compiler hangt er zelf een vangnet bij.

En daarom is het belangrijk voor deze les. Generics vermenigvuldigen functies, inlining wist ze, en panics voegen code toe die niemand schreef. Wie de binary leest, ziet dus iets heel anders dan wat de programmeur schreef.""",
["Wat jij schrijft ≠ wat er in de binary zit: drie veranderingen",
 "Generics: één vorm, veel koekjes (kopie per type)",
 "Inlining: de saus in het recept zelf schrijven (functie verdwijnt)",
 "Panics: vangnet dat de compiler er zelf bij hangt",
 "Gevolg: vermenigvuldigen, wissen, toevoegen",
 "Examen: de drie begrippen in eigen woorden uitleggen",
 "→ Eerst generics"], kern=True))

A.append(slide('kb-generics', 'Generics: één functie, drie kopieën',
    row(col(code(voorbeeld('generics.rs'), 'rust', 25),
            ul(['`<T: …>`: T is een **type parameter** voor een type',
                '`PartialOrd`: T moet te **vergelijken** zijn',
                '`Copy`: T mag **gekopieerd** worden'], size=30), flex='1.25'),
        col(h3('In de debug-build (nm)', 36),
            code('''
…8generics8grootstelEB2_   l = i32
…8generics8grootstedEB2_   d = f64
…8generics8grootstecEB2_   c = char''', 'bash', 25),
            card('Waarom drie?', 'De processor vergelijkt een geheel getal en een float met een **andere instructie** (`subs` en `fcmp`).', size=31),
            rood('Monomorphization', 'Per gebruikt type een aparte kopie. `grootste<T>` zelf bestaat niet in de binary.', size=31),
            p('In de release-build zijn er hier **nul** over: de compiler rekende `7`, `2.5` en `z` zelf al uit.', 28, '#595959')), gap=44),
"""We beginnen met generics. Stel dat je een functie wil die de grootste van twee waarden geeft. Zonder generics moet je ze drie keer schrijven: voor gehele getallen, voor floats en voor letters. Met generics schrijf je ze één keer.

Lees de code. inline(never) bovenaan vraagt de compiler om de functie niet weg te smelten; dat is enkel voor onze proef. fn grootste, en dan tussen scherpe haken T. T is een type parameter: hier komt straks een type. a en b zijn allebei van dat type, en het resultaat ook.

Na de dubbele punt staan de voorwaarden. PartialOrd betekent: waarden van dit type moet je met groter-dan kunnen vergelijken. Zonder die voorwaarde weigert de compiler a groter dan b, want hij weet niet of dat bestaat voor elk type. Copy betekent: de waarde mag gewoon gekopieerd worden, zoals bij een getal. Zulke eisen heten traits; je kan ze vergelijken met een interface in Java.

De functie zelf is eenvoudig: is a groter dan b, geef a terug, anders b.

In main roepen we ze drie keer op. Met 3 en 7 leidt de compiler af dat T een i32 is. Met 2.5 en 1.5 is T een f64. Met twee letters is T een char. De uitvoer is 7, 2.5 en z.

Rechts wat er echt in de binary zit. nm toont drie functies die allemaal grootste heten. Ze verschillen in één letter achteraan: l voor i32, d voor f64, c voor char. De namen zijn ingekort en de uitleg achter elke regel hebben wij toegevoegd. Dit zijn de drie koekjes. Dat proces heet monomorphization, van mono, één, en morf, vorm: van de functie met veel vormen maakt de compiler functies met één vorm.

Waarom kan één versie niet volstaan? Omdat de processor andere instructies heeft voor gehele getallen en floats. In onze binary vergelijkt de i32-versie met subs, aftrekken en kijken wat het teken is, en de f64-versie met fcmp. Java en C# lossen dat deels tijdens het draaien op, Rust doet het vooraf.

Dan de verrassing onderaan. In de release-build vinden we geen enkele kopie terug. Alle invoer staat vast in de broncode, dus de compiler rekende de antwoorden zelf uit. In main staat rechtstreeks het getal 7. Met echte invoer zouden er wel kopieën blijven.

Wat betekent het voor de reverse engineer? Hij ziet drie functies die sterk op elkaar lijken en moet zelf ontdekken dat het er oorspronkelijk één was. In een echt programma met Vec, HashMap en Option zijn dat er honderden.""",
["Zonder generics: drie keer dezelfde functie schrijven",
 "T = type parameter; PartialOrd = te vergelijken, Copy = kopieerbaar (traits ≈ interfaces)",
 "Compiler leidt T af uit de argumenten: i32, f64, char",
 "nm (debug): drie keer grootste, laatste letter l / d / c = i32 / f64 / char",
 "Waarom: andere instructie voor int (subs) en float (fcmp)",
 "Release: nul kopieën, want de antwoorden zijn vooraf uitgerekend",
 "Examen: monomorphization uitleggen met een voorbeeld",
 "→ Inlining"], kern=True, bron=EIGEN2))

A.append(slide('kb-inlining', 'Inlining: de functie die verdween',
    row(col(code(voorbeeld('inline_klein.rs'), 'rust', 25),
            h3('Release: de volledige functie `totaal`', 34),
            code('''
lsl w8, w0, #1      # w8 = punten * 2
add w0, w8, #0x14   # resultaat = w8 + 20
ret                 # klaar''', 'bash', 25), flex='1.1'),
        col(tabel(['Stap', 'Formule'],
                  [['1. Jouw code', '`met_bonus(punten) * 2`'],
                   ['2. Inlinen', '`(punten + 10) * 2`'],
                   ['3. Vereenvoudigen', '`punten * 2 + 20`']], [44, 56], 31),
            rood('`met_bonus` bestaat niet meer', 'En de **10** ook niet: er staat **20** (`0x14`).', size=32),
            card('Ook een keten smelt samen', '`.iter().filter(..).sum()` en een gewone loop gaven **exact dezelfde** instructies (`inlining.rs`).', size=31)), gap=44)
    + p('Een decompiler ziet enkel `punten * 2 + 20`. Dat is **juist**, maar de bedoeling ("10 bonuspunten, dan verdubbelen") is **onherroepelijk weg**.', 32, ROOD),
"""Nu inlining. Lees eerst het programma linksboven. met_bonus krijgt een aantal punten en telt er 10 bij. totaal roept met_bonus op en verdubbelt het resultaat. main heeft een getal nodig dat de compiler niet vooraf kent, anders rekent hij alles zelf uit zoals daarnet. Daarom gebruiken we args().count(), het aantal argumenten op de commandoregel. Zonder argumenten is dat 1, namelijk de naam van het programma zelf. Dus: 1 plus 10 is 11, maal 2 is 22.

Wat kost een function call? De processor moet onthouden waar hij was, de argumenten op de juiste plaats zetten, springen, rekenen en terugspringen. Voor een optelling is dat meer werk dan de optelling zelf.

Volg de tabel rechts. Stap één is jouw code. Stap twee is het inlinen: de oproep wordt vervangen door de inhoud, punten plus 10. Stap drie kan pas nu: de compiler ziet de hele formule en werkt de haakjes uit, zoals in de wiskundeles. Punten plus 10, maal 2, is punten maal 2 plus 20.

Linksonder de echte machinecode van totaal, drie instructies. De uitleg achter het hekje hebben wij toegevoegd. w0 is het register met het argument, punten. lsl, logical shift left, schuift alle bits één plaats naar links. In het tientallig stelsel maakt een nul achteraan het getal tien keer groter, in het binaire stelsel twee keer. Dus: maal twee. Dan add: tel er hexadecimaal 14 bij, dat is 20. ret geeft het resultaat terug in w0.

Kijk wat er verdwenen is. De functie met_bonus staat niet meer in de binary: in de debug-build toont nm haar nog, in de release-build niet. En het getal 10 bestaat niet meer. Wie zoekt naar 10 bonuspunten, vindt 20.

Hetzelfde gebeurt met ketens. iter().filter().sum() ziet eruit als drie function calls. In het bestand inlining.rs staat die keten naast een gewone loop. We vergeleken de machinecode: exact dezelfde instructies. Dat noemt Rust zero-cost abstractions: leesbaar schrijven kost niets tijdens het draaien.

De keerzijde: een decompiler kan die abstracties niet terugvinden. Hij ziet enkel punten maal 2 plus 20, en dat klopt. Maar dat het 10 bonuspunten waren die daarna verdubbeld werden, is voorgoed weg. Geen enkele tool of AI kan dat zeker weten, enkel gokken.""",
["Een oproep kost springen en klaarzetten; kleine functie → inhoud invullen",
 "1 → (1 + 10) * 2 = 22; args().count() = 1 zonder argumenten",
 "met_bonus(p) * 2 → (p + 10) * 2 → p * 2 + 20",
 "lsl #1 = bits één plaats links = maal 2; 0x14 = 20",
 "met_bonus weg én het getal 10 weg",
 "filter/sum-keten en loop: identieke instructies (inlining.rs)",
 "Examen: inlining uitleggen en waarom de bedoeling niet terug te vinden is",
 "→ Panics"], kern=True, bron=EIGEN2 + '; uitleg bij assembly toegevoegd'))

A.append(slide('kb-panic', 'Panics: code die je niet geschreven hebt',
    row(col(code(voorbeeld('panic.rs'), 'rust', 25),
            h3('Wat verschijnt er?', 34),
            code('''
thread 'main' panicked at panic.rs:3:5:
index out of bounds:
  the len is 3 but the index is 5''', 'bash', 25)),
        col(h3('De functie `kies`, release', 34),
            code('''
cmp  x1, #0x2        # index > 2 ?
b.hi naar_panic      # ja: naar de fout
ldr  w0, [x0, x1, lsl #2]  # punten[i]
ret
naar_panic:
...
bl   panic_bounds_check    # stopt''', 'bash', 25),
            groen('Goed voor jou', 'C zou **gewoon verder lezen** in andermans geheugen. Rust stopt.', size=31),
            rood('Goed voor de reverse engineer', '`panic.rs` staat **ook na strippen** nog als tekst in de binary.', size=31)), gap=44),
"""Tot slot panics. Een panic is de manier waarop Rust zegt: dit kan niet kloppen, ik stop. Het is iets anders dan een Result. Een Result gebruik je voor fouten die je verwacht, zoals een ontbrekende code. Een panic is voor programmeerfouten.

Lees het programma. kies krijgt een lijst van punten en een positie i, en geeft het element op die positie. usize is het type voor posities: een geheel getal dat nooit negatief is. In main heeft de lijst drie elementen, op posities 0, 1 en 2. i is het aantal argumenten plus 4, dus 5. We vragen dus een element dat niet bestaat.

Linksonder wat er verschijnt als je het draait, licht ingekort. De melding noemt het bestand, panic.rs, regel 3 en kolom 5. Ze zegt ook wat er mis is: de lengte is 3, maar de index is 5. Het programma eindigt met exitcode 101.

Kijk nu terug naar de broncode. Waar staat die controle? Nergens. Er staat enkel punten met i tussen rechte haken. De compiler heeft ze toegevoegd, en rechts zie je ze. De uitleg achter het hekje en de naam naar_panic zijn van ons, en drie puntjes staan voor weggelaten regels.

x0 is het adres van de lijst, x1 is de positie i. De eerste regel vergelijkt i met 2. Waarom 2 en niet 3? De compiler zag dat de lijst altijd drie elementen heeft, dus 2 is de laatste geldige positie. b.hi betekent: spring als het hoger is. Is i dus 3 of meer, dan springen we naar het error path.

Is alles in orde, dan leest ldr het element. Het adres is x0 plus x1 maal 4, want een i32 is 4 bytes groot; lsl 2 is maal vier, twee plaatsen schuiven. En dan ret.

Het error path zet de index, de lengte en de plaats in de broncode klaar en roept panic_bounds_check op. Die functie keert nooit terug. Onthoud dat: in deel drie zien we hoe een decompiler daardoor volledig de mist ingaat.

Waarom doet Rust dit? In C compileert en draait hetzelfde programma zonder controle en lees je gewoon geheugen van iets anders. Dat heet een out-of-bounds read, en daar komen veel beveiligingslekken vandaan.

Maar de foutmelding heeft een bestandsnaam nodig, en die moet dus in de binary staan. We stripten het programma en zochten met strings: panic.rs staat er nog. Symbolen strippen verwijdert namen van functies, geen gewone tekst. Elke panic-plaats in een programma verraadt zo een bestandsnaam, en daarmee de structuur van het project.

Kan je het vermijden? Ja: met punten.get(i) krijg je een Option in plaats van een panic. En met remap-path-prefix verander je de paden in de binary. Laat studenten de index eens veranderen naar plus 1, dan drukt het programma 200 af.""",
["Panic = programmeerfout, programma stopt; Result = verwachte fout",
 "Lijst van 3 (posities 0–2), i = 1 + 4 = 5 → buiten de lijst",
 "De controle staat nergens in de broncode: de compiler voegde ze toe",
 "cmp x1, #2 + b.hi: hoger dan 2 → error path; ldr: adres + i * 4",
 "panic_bounds_check keert nooit terug → zie deel 3 (4.028 regels)",
 "C leest gewoon verder (out-of-bounds read)",
 "Na strip staat panic.rs er nog: strip verwijdert namen, geen tekst",
 "Oefening: + 1 i.p.v. + 4 → 200; of punten.get(i)",
 "Examen: wat een panic is en waarom hij informatie verraadt",
 "→ Van broncode naar binary"], kern=True, bron=EIGEN2 + '; uitleg bij assembly toegevoegd'))

A.append(slide('rust-build', 'Van Rust-broncode naar binary: een keten van vertalers',
    p('De afstand tussen Rust en een processor is **te groot voor één stap**. De compiler vertaalt in stappen, telkens **eenvoudiger** en **dichter bij de machine**.', 36)
    + tabel(['Stap', 'Wat gebeurt er?', 'Vergelijk: een roman vertalen'],
            [['1. Broncode', 'Wat jij schrijft', 'Het manuscript'],
             ['2. HIR: High-level Intermediate Representation', 'Handige schrijfwijzen worden **uitgeschreven**', 'Afkortingen voluit, dan controleren of alle woorden kloppen'],
             ['3. MIR: Mid-level Intermediate Representation', 'Alles wordt **basic blocks en jumps**; hier kijkt de **borrow checker**', 'Een strak scenario, scène per scène, waarin je fouten in het verhaal ziet'],
             ['4. LLVM IR: Intermediate Representation van LLVM', 'Gedeelde **IR** van veel compilers; hier wordt **geoptimaliseerd**', 'Een bureau dat voor alle talen inkort en herschrijft'],
             ['5. Machinecode', 'Instructies voor **één soort processor**', 'De vertaling in de taal van de lezer'],
             ['6. Binary', 'De **linker** plakt alles samen, met de bibliotheken', 'Het gebonden boek']], [30, 37, 33], 28)
    + p('Bij elke stap verdwijnt er informatie. Een reverse engineer krijgt enkel **stap 6** en wil terug naar **stap 1**.', 34, ROOD),
'''Hoe wordt jouw Rust-code een programma dat een processor kan uitvoeren? Niet in één stap. Jouw code kent types, loops, eigenaars en error handling. Een processor kent enkel heel kleine opdrachten: zet dit getal in dat vakje, tel op, vergelijk, spring. Dat verschil is te groot. Daarom werkt de compiler met tussenstappen, intermediate representations of kortweg IR's. Elke IR is eenvoudiger dan de vorige en staat dichter bij de machine.

Vergelijk het met het uitgeven van een roman in een andere taal. Je begint met een manuscript. Eerst schrijf je alle afkortingen voluit en controleer je of alle woorden kloppen. Dat is HIR, high-level intermediate representation. Dan maak je een strak scenario, scène per scène, waarin je ziet of het verhaal klopt: iemand die al dood is, mag in scène vijf niet meer spreken. Dat is MIR, de mid-level representation. De borrow checker zoekt precies dat soort fouten: een waarde die al weg is, mag je niet meer gebruiken. Tot hier is alles het werk van rustc, de Rust-compiler.

Daarna gaat het naar een gespecialiseerd bureau dat voor veel uitgevers werkt: LLVM. Ook de C-compiler clang en Swift gebruiken het. LLVM heeft een eigen IR, LLVM IR. IR staat gewoon voor intermediate representation. LLVM kort in en herschrijft, en maakt er machinecode van voor jouw processor. Ten slotte bindt de linker alles samen tot één bestand.

Je hoeft de afkortingen niet als een rijtje te kennen. Onthoud wat er in elke stap gebeurt en wat er verdwijnt. We volgen nu één klein programma door de keten, met de echte uitvoer van de compiler.''',
["Te groot voor één stap: IR's, telkens eenvoudiger",
 "HIR: uitschrijven en types controleren; MIR: basic blocks en jumps, borrow checker",
 "LLVM IR: gedeeld met clang en Swift, hier wordt geoptimaliseerd",
 "Machinecode: voor één processor; linker: alles samen in één bestand",
 "Vergelijking: manuscript → voluit → scenario → bureau → vertaling → boek",
 "Examen: per stap zeggen wat er gebeurt (geen afkortingen opdreunen)",
 "→ Stap 2: HIR"], kern=True))

A.append(slide('build-hir', 'Stap 2: HIR schrijft alles voluit',
    p('**HIR** = High-level Intermediate Representation', 28, '#595959') + row(col(h3('Wat jij schrijft', 38),
            code('''
fn main() {
    for x in 0..3 {
        println!("{x}");
    }
}''', 'rust', 27),
            card('Syntactic sugar', 'Een schrijfwijze die het leven **gemakkelijker** maakt, maar die de taal niet echt nodig heeft.', size=32)),
        col(h3('Wat de compiler ervan maakt', 38),
            code('''
fn main() {
    let mut iter = (0..3).into_iter();
    loop {
        match iter.next() {
            None => break,
            Some(x) => println!("{x}"),
        }
    }
}''', 'rust', 27)), gap=44)
    + p('De `for` is **verdwenen**. Hier controleert rustc ook de **types**.', 33)
    + p('Verloren: of je een `for`, een `while` of een `loop` schreef.', 34, ROOD),
'''We volgen de keten met echte uitvoer. Eerst HIR. Het programma links drukt 0, 1 en 2 af met een for-loop. 0..3 is een bereik: van 0 tot, maar niet met, 3.

Een for-loop is syntactic sugar. Dat is een schrijfwijze die het leven gemakkelijker maakt, maar die je ook met andere bouwstenen kan maken. Rechts zie je wat de compiler ervan maakt. We lieten rustc de HIR afdrukken en schreven die als gewone, uitvoerbare Rust. De echte HIR is iets langer, vooral door println.

Lees het rechterstuk. iter is een iterator: een voorwerp dat je telkens om het volgende element kan vragen. loop is een oneindige loop. In elke ronde vragen we iter.next(). Dat geeft een Option terug, die je kent van daarstraks. Is het None, dan is het bereik op en springen we met break uit de loop. Is het Some met een waarde, dan heet die waarde x en drukken we ze af.

Kopieer beide programma's en voer ze uit: exact dezelfde uitvoer. Waarom doet de compiler dit? Omdat alle volgende stappen dan maar één soort loop moeten begrijpen, in plaats van drie.

In deze fase controleert rustc ook de types. Geef je een tekst waar een getal verwacht wordt, dan stopt het hier.

Wat is er verloren? Of de programmeur een for, een while of een loop gebruikte. Een decompiler die een for-loop toont, heeft dat gegokt omdat het patroon erop lijkt.''',
["0..3 = 0, 1, 2; for = syntactic sugar",
 "iter.next() geeft Some(x) of None; None → break",
 "Waarom: verdere stappen hoeven maar één soort loop te kennen",
 "Hier: type checking",
 "Demo: beide programma's geven dezelfde uitvoer",
 "Verloren: for, while of loop?",
 "→ Stap 3: MIR"], kern=True, bron='rustc 1.99.1, -Zunpretty=hir, vereenvoudigd (01/12/2026)'))

A.append(slide('build-mir', 'Stap 3: MIR maakt er basic blocks en jumps van',
    p('**MIR** = Mid-level Intermediate Representation', 28, '#595959') + row(col(h3('Het programma dat we volgen', 36),
            code(voorbeeld('stappen.rs'), 'rust', 22),
            groen('Hier kijkt de borrow checker', 'Blokken en pijlen tonen **elk pad**. Zo ziet hij tot waar een borrow loopt.', size=31)),
        col(h3('MIR van `korting` (ingekort)', 36),
            code('''
bb0: {
    _2 = Gt(_1, 100);        // _1 = punten
    switchInt(_2) -> [0: bb2, otherwise: bb1];
}
bb1: { _0 = 10; goto -> bb3; }
bb2: { _0 = 0;  goto -> bb3; }
bb3: { return; }             // geeft _0''', 'rust', 24),
            card('Zo lees je het', '`bb` = **basic block**: regels die altijd samen lopen. `Gt` = groter dan. `switchInt`: is het 0 (onwaar) → `bb2`, anders → `bb1`.', size=31)), gap=44)
    + p('Verloren: de `if`. Dit is de **control-flow graph** die een decompiler later terugzoekt.', 33, ROOD),
'''Nu MIR. Links het programma dat we vanaf hier volgen: korting geeft 10 als je meer dan 100 punten hebt, anders 0. main berekent punten als het aantal argumenten maal 150. Zonder argumenten is dat 150, dus het programma drukt 10 af.

Rechts de MIR die de compiler ervan maakte. We hebben enkele regels en typeaanduidingen weggelaten en commentaar toegevoegd. MIR kent geen if meer. Ze kent enkel genummerde vakjes en blokken.

De vakjes: underscore 1 is het eerste argument, punten. Underscore 0 is altijd het resultaat. Underscore 2 is een hulpregister voor waar of onwaar.

De blokken heten bb, basic block. Een basic block is een rijtje opdrachten dat altijd volledig van boven naar onder loopt. Op het einde staat een jump.

bb0: Gt staat voor greater than. Vakje 2 krijgt het antwoord op: is punten groter dan 100? Dan switchInt, kies op basis van een getal. Onwaar is 0, en dan gaan we naar bb2. In alle andere gevallen naar bb1.

bb1: zet 10 in het resultaat en ga naar bb3. bb2: zet 0 in het resultaat en ga naar bb3. bb3: stop en geef het resultaat terug. Teken dit op het bord als vier vakjes met pijlen: je krijgt een ruit. Die tekening heet een control-flow graph.

Waarom kijkt de borrow checker net hier? Omdat elk mogelijk pad nu zichtbaar is als een pijl. Hij kan voor elke borrow nagaan langs welke pijlen hij nog gebruikt wordt. Daarom weet hij dat een borrow eindigt bij het laatste gebruik en niet bij de accolade.

Wat is verloren? De if. En onthoud de ruit: in deel zeven zien we dat een decompiler exact die tekening weer opbouwt uit de machinecode.''',
["Programma: > 100 → 10, anders 0; 1 × 150 = 150 → drukt 10 af",
 "_1 = punten, _0 = resultaat, _2 = waar/onwaar",
 "bb = basic block; Gt = groter dan; switchInt: 0 → bb2, anders bb1",
 "Teken op het bord: ruit met vier blokken = control-flow graph",
 "Borrow checker hier, want elk pad is een pijl",
 "Verloren: de if",
 "Examen: basic block en control-flow graph uitleggen",
 "→ Stap 4: LLVM IR"], kern=True, bron='rustc 1.99.1, --emit=mir, ingekort (01/12/2026)'))

A.append(slide('build-llvm', 'Stap 4: LLVM herschrijft je code',
    p('**IR** = Intermediate Representation; LLVM is vandaag gewoon een naam (vroeger: Low Level Virtual Machine)', 32, '#595959') + row(col(h3('LLVM IR vóór (opt-level 0)', 36),
            code('''
  %_2 = icmp sgt i32 %punten, 100
  br i1 %_2, label %bb1, label %bb2
bb2:
  store i32 0, ptr %_0
  br label %bb3
bb1:
  store i32 10, ptr %_0
  br label %bb3
bb3:
  %0 = load i32, ptr %_0
  ret i32 %0''', 'bash', 23)),
        col(h3('LLVM IR na (opt-level 3)', 36),
            code('''
  %_2 = icmp sgt i32 %punten, 100
  %.  = select i1 %_2, i32 10, i32 0
  ret i32 %.''', 'bash', 23),
            card('Zo lees je het', '`icmp sgt` = is groter dan. `br` = spring. `store`/`load` = schrijf/lees geheugen. `select` = **kies** de eerste of de tweede waarde.', size=28),
            groen('Waarom één gedeelde IR?', 'Rust, C en Swift gaan **allemaal** naar LLVM IR. Eén optimizer voor alle talen en alle processoren.', size=28)), gap=44)
    + p('Vier blokken werden **één**, zonder enige jump. Verloren: de **vorm** van je code.', 36, ROOD),
'''Stap vier. rustc geeft zijn werk door aan LLVM, in een eigen intermediate representation: LLVM IR. Dat is een taal die op assembly lijkt, maar niet voor een echte processor bedoeld is. Het voordeel: Rust, C en Swift vertalen allemaal naar dezelfde IR. LLVM moet de optimalisaties maar één keer schrijven, en maar één keer naar elke processor vertalen. Je herkent het idee uit de les over WebAssembly.

Links hoe het eruitziet zonder optimalisatie, ingekort. Je herkent de ruit van MIR. icmp sgt, integer compare signed greater than: is punten groter dan 100? br, branch, springt naar bb1 of bb2. In die blokken wordt met store 10 of 0 in het geheugen geschreven. bb3 leest dat met load terug en geeft het terug met ret.

Wie goed kijkt, ziet hoe omslachtig dat is: een waarde naar het geheugen schrijven om ze meteen weer te lezen.

Rechts dezelfde functie na de optimalisatie. Drie regels. De vergelijking is gebleven. select kiest: is de vergelijking waar, neem dan 10, anders 0. En ret geeft het terug. De vier blokken, de jumps en het geheugen zijn weg.

Waarom is dat beter? Een moderne processor werkt vooruit en gokt welke kant een branch uitgaat. Gokt hij fout, dan moet hij werk weggooien. Zonder branch valt er niets te gokken.

Wat is verloren? De vorm. Iemand die dit leest, kan niet weten of er een if-else stond, een match, of een berekening. Het gedrag is bewaard, de vorm niet. Dit is de stap waar de meeste herkenbaarheid verdwijnt: ook het inlinen van daarnet gebeurt hier.''',
["LLVM IR: assembly-achtige IR, gedeeld door Rust, C en Swift",
 "icmp sgt = groter dan; br = spring; store/load = geheugen; select = kies",
 "Vóór: vier blokken en geheugen; na: drie regels, geen jump",
 "Waarom sneller: processor hoeft geen branch te voorspellen",
 "Verloren: de vorm (if, match of berekening?); ook inlining gebeurt hier",
 "Examen: uitleggen wat een optimizer doet met dit voorbeeld",
 "→ Stap 5 en 6"], kern=True, bron='rustc 1.99.1, --emit=llvm-ir, ingekort (01/12/2026)'))

A.append(slide('build-machine', 'Stap 5 en 6: machinecode en de linker',
    tabel(['Bytes (hex)', 'Assembly', 'In gewone taal'],
          [['52800148', '`mov  w8, #0xa`', 'Zet 10 klaar in register w8'],
           ['7101901f', '`cmp  w0, #0x64`', 'Vergelijk punten (w0) met 100'],
           ['1a9fc100', '`csel w0, w8, wzr, gt`', 'Groter? Dan 10 (w8), anders 0 (wzr)'],
           ['d65f03c0', '`ret`', 'Klaar: het antwoord staat in w0']], [22, 34, 44], 34)
    + flow(card('Jouw functies + crates + std', 'losse stukken machinecode', size=32), card('Linker', 'zoekt alles bij elkaar, vult de adressen in', size=32),
           rood('Binary', '**één** bestand dat je kan starten', size=32))
    + ul(['**Machinecode** is gewoon de eerste kolom: getallen. **Assembly** is dezelfde inhoud, leesbaar geschreven',
          '**Static linking**: bijna al die bibliotheekcode zit **mee in jouw bestand**. Daarom is zelfs een klein programma groot'], size=32)
    + p('De reverse engineer start bij de **eerste kolom**, en moet eerst uitzoeken wat van jou is en wat van `std`.', 33, ROOD),
'''De laatste twee stappen. LLVM maakt machinecode: getallen die de processor rechtstreeks uitvoert. Op deze processor is elke instructie precies vier bytes. Links staan ze hexadecimaal, in het midden dezelfde instructie leesbaar geschreven als assembly, rechts in gewone taal.

We lezen ze. mov zet 10, hexadecimaal a, klaar in register w8. Een register is een heel snel vakje in de processor. cmp vergelijkt w0 met 100, hexadecimaal 64. Het eerste argument van een functie zit op deze processor altijd in w0, dus dat zijn de punten. csel, conditional select: was het groter dan, gt, neem dan w8, anders wzr. wzr is een speciaal vakje dat altijd nul bevat. Het resultaat komt in w0, want daar verwacht de aanroeper het antwoord. ret keert terug.

Vergelijk dat met de select van daarnet: het is bijna één op één. En vergelijk het met de broncode: if punten groter dan 100, 10, else 0. De logica staat er volledig, met 10 en 100, maar alle woorden zijn weg.

Dan de linker. Jouw functies zijn nog losse stukken. Ze gebruiken ook andere code: println komt uit de standaardbibliotheek, en misschien gebruik je crates, bibliotheken van anderen. De linker zoekt alles bij elkaar, vult de adressen in en maakt er één bestand van. Rust linkt standaard statisch: de bibliotheekcode zit mee in jouw bestand. Dat is handig, want je kan dat ene bestand naar een andere computer kopiëren. Maar daarom telt ons kortingsprogramma van twintig regels meer dan 220.000 bytes machinecode.

De reverse engineer krijgt enkel de eerste kolom van de tabel, voor al die functies samen. Assembly maken is gemakkelijk: dat doet de disassembler. Uitzoeken welke functies van jou zijn, en wat ze betekenen, is het echte werk.''',
["Elke instructie hier = 4 bytes (x86: heel andere bytes); bytes en assembly zijn dezelfde inhoud",
 "w0 = argument en resultaat, w8 = hulpregister, wzr = altijd 0",
 "mov 10 · cmp met 100 · csel kiest · ret",
 "Linker: jouw functies + crates + std → één bestand (statisch)",
 "Daarom meer dan 220.000 bytes machinecode voor een klein programma",
 "Examen: de vier instructies uitleggen; wat doet een linker?",
 "→ Wat kan je zelf instellen?"], kern=True, bron='rustc 1.99.1, objdump op arm64 (01/12/2026)'))

A.append(slide('build-strip', 'Probeer zelf: wat doet `strip`?',
    row(col(code('''
rustc -O korting.rs -o met
rustc -O -C strip=symbols korting.rs -o zonder

nm met    | grep bereken_korting
nm zonder | grep bereken_korting''', 'bash', 27, kopie='rustc -O korting.rs -o met\nrustc -O -C strip=symbols korting.rs -o zonder\nnm met    | grep bereken_korting\nnm zonder | grep bereken_korting\n'),
            card('Wat is een symbool?', 'Een **naamkaartje**: "op adres 0x100000a80 begint `bereken_korting`". De processor heeft het **niet nodig**, jij en je debugger wel.', size=32)),
        col(tabel(['', 'Met', 'Zonder'],
                  [['`bereken_korting` te vinden?', '**ja**', '**nee**'],
                   ['Regels van `nm`', '881', '72'],
                   ['Bestand (bytes)', '489.960', '359.840'],
                   ['Machinecode (bytes)', '221.436', '**221.436**']], [52, 24, 24], 32),
            rood('Strip verandert geen enkele instructie', 'Enkel de naamkaartjes verdwijnen. De code blijft **exact** dezelfde.', size=33)), gap=44)
    + p('Standaard stript `cargo build --release` **niet**. Zet zelf `strip = "symbols"` in `Cargo.toml`.', 34, ROOD),
'''In plaats van een lijst met instellingen bekijken we de ene die voor deze les het meest telt: strip. Je kan dit zelf nadoen met korting.rs uit de map voorbeelden, op macOS of Linux.

De eerste twee regels compileren hetzelfde programma twee keer. -O zet de optimalisaties aan. De tweede keer vragen we met strip is symbols om de symbolen te verwijderen. Dan vragen we met nm welke symbolen er in elk bestand zitten, en zoeken we met grep naar onze functie.

Wat is een symbool? Een naamkaartje. Het zegt: op dit adres begint de functie bereken_korting. De processor heeft dat niet nodig, die springt gewoon naar het adres. Een debugger, een crashrapport en een reverse engineer hebben er wel veel aan.

Kijk naar de tabel. Met symbolen vindt nm onze functie, zonder niet. Het aantal regels van nm zakt van 881 naar 72, en het bestand wordt 130.000 bytes kleiner. Maar kijk naar de laatste rij: evenveel machinecode. We hebben de bytes vergeleken en ze zijn identiek. Strip verandert dus geen enkele instructie. Alles wat het programma doet, staat er nog.

Dat is een goede vergelijking voor de rest van de les: strippen is de naamkaartjes van de deuren halen. De kamers blijven staan, je moet ze nu wel zelf binnengaan om te weten wat er is.

Let op: cargo build --release stript standaard niet. Je moet het zelf vragen in Cargo.toml. Andere instellingen, zoals LTO en panic is abort, komen op het einde van de les terug als we bespreken wat je als ontwikkelaar kan doen.''',
["Zelfde programma twee keer, één keer met strip=symbols; nm toont symbolen",
 "Symbool = naamkaartje bij een adres; processor heeft het niet nodig",
 "881 → 72 regels, 130.000 bytes kleiner, maar identieke machinecode",
 "Vergelijking: naamkaartjes van de deuren, kamers blijven",
 "cargo build --release stript standaard niet",
 "Examen: wat verwijdert strip wel en niet?",
 "→ Case: wat als je één bestand vergeet te strippen?"], kern=True, bron=EIGEN2 + '; Cargo Book, Profiles'))

# ------------ RE ------------
A.append(divider('div-re', 'Deel 2', 'Wat is reverse engineering?', 'Hoe ga je van bytes naar betekenis?',
"""We weten nu wat een compiler doet. Reverse engineering gaat de omgekeerde weg: van bytes terug naar betekenis. We kijken naar de definitie, de redenen, de lagen en de werkwijze.""",
["De omgekeerde weg: van bytes naar betekenis", "→ Definitie"]))

A.append(slide('kb-re', 'Wat is reverse engineering?',
    p('**Reverse engineering** is het onderzoeken van een **afgewerkt product** om te begrijpen **hoe het werkt**, zonder toegang tot het ontwerp of de broncode.', 38)
    + row(col(h3('Waarom doen mensen dat?'),
              ul(['**Malware**: wat doet dit verdachte bestand?',
                  '**Kwetsbaarheden**: zit er een lek in deze firmware?',
                  '**Patch diffing**: wat is er stil gerepareerd?',
                  '**Interoperabiliteit**: een ongedocumenteerd formaat',
                  '**Onderhoud en bewaring**: broncode kwijt, oude games',
                  '**Controle**: doet de app wat ze belooft?'], size=32), flex='1.3'),
          col(rood('Maar ook', 'Licenties omzeilen, cheats, namaak, exploits', size=34),
              groen('Onthoud', 'Het doel is **begrip**. Broncode terugkrijgen is hoogstens een middel.', size=34)), gap=56),
"""Reverse engineering is het onderzoeken van een afgewerkt product om te begrijpen hoe het werkt, zonder het ontwerp of de broncode. Het komt uit de klassieke techniek: een motor uit elkaar halen om te zien hoe hij werkt.

De redenen zijn heel verschillend. Beveiligingsonderzoekers analyseren malware en zoeken lekken. Bedrijven willen hun programma laten samenwerken met een formaat dat nergens gedocumenteerd is. Een organisatie heeft de broncode van een twintig jaar oud programma niet meer. Liefhebbers willen oude games bewaren. En journalisten of toezichthouders controleren of een app doet wat ze belooft.

Dezelfde technieken dienen ook om licenties te omzeilen, cheats te maken of exploits te bouwen. De techniek is neutraal, het gebruik niet. Op het einde van de les bekijken we wat wettelijk mag. Onthoud vooral: het doel is begrip. Broncode terugkrijgen is hoogstens een middel.""",
["Definitie: afgewerkt product onderzoeken om te begrijpen hoe het werkt",
 "Redenen: malware, lekken, patch diffing, interoperabiliteit, onderhoud, controle",
 "Ook misbruik: licenties, cheats, namaak",
 "Doel = begrip, niet broncode",
 "Examen: definitie + drie legitieme redenen",
 "→ De lagen"], kern=True))

A.append(slide('kb-lagen', 'Disassembler versus decompiler',
    tabel(['Laag', 'Ons voorbeeld', 'Gereedschap'],
          [['Broncode', '`if (klant->punten > 100)`', 'editor'],
           ['Pseudocode', '`if (arg0[0x2] <= 0x64)`', '**decompiler**: een *reconstructie*'],
           ['Assembly', '`cmp w9, #0x64`', '**disassembler**: een *vertaling*'],
           ['Machinecode', 'bytes', 'hex-editor']], [20, 42, 38], 34)
    + row(card('Disassembler', 'Zet machinecode om naar assembly. Bijna één-op-één.', size=34),
          rood('Decompiler', 'Maakt er C-achtige **pseudocode** van. Moet types, variabelen en structuur **raden**.', size=34), gap=32)
    + p('Decompilers voor **bytecode** (Java, C#) hoeven veel minder te raden: daar staan namen en types nog in.', 33, '#595959'),
"""Twee begrippen die vaak door elkaar gehaald worden. Een disassembler zet machinecode om naar assembly. Dat is een vertaling, bijna één-op-één: elke instructie in bytes wordt één leesbare instructie.

Een decompiler gaat verder en probeert een hogere taal te maken, meestal iets dat op C lijkt. Dat noemen we pseudocode. Dat is geen vertaling maar een reconstructie. De decompiler moet raden wat de types zijn, welke registers samen één variabele vormen, en of een jump een if of een loop was.

In de tabel zie je dezelfde regel op vier lagen. Merk op hoe de vergelijking groter dan honderd in de pseudocode kleiner dan of gelijk aan hexadecimaal 64 wordt, met de takken omgewisseld. Hexadecimaal 64 is honderd. Het gedrag is hetzelfde, de vorm niet.""",
["Disassembler = vertaling (bijna 1-op-1); decompiler = reconstructie",
 "Pseudocode is niet de broncode",
 "0x64 = 100; takken omgewisseld, gedrag gelijk",
 "Examen: het verschil uitleggen",
 "→ Statisch en dynamisch"], kern=True))

A.append(slide('kb-statisch', 'Static en dynamic analysis',
    row(card('Statisch: lezen', size=40), groen('Dynamisch: uitvoeren en meekijken', size=40), gap=40)
    + row(col(ul(['Strings, imports, assembly, pseudocode',
                  'Ziet **alle** code',
                  'Weet niet **welke** code echt loopt',
                  'Versleutelde delen blijven gesloten',
                  'Veilig: er wordt niets uitgevoerd'], size=36)),
          col(ul(['Debugger, netwerk, system calls, Frida',
                  'Ziet **echte waarden**, ook ontsleutelde',
                  'Enkel het **pad van nu**',
                  'Kan gedetecteerd worden',
                  'Malware: enkel in een **geïsoleerde VM**'], size=36)), gap=56)
    + p('In de praktijk: statisch een **vermoeden** opbouwen, dynamisch **toetsen**.', 38, ROOD),
"""Er zijn twee manieren van werken. Static analysis leest het bestand zonder het uit te voeren. Je ziet alle code, ook delen die zelden lopen, maar je weet niet welke delen echt uitgevoerd worden. Wat versleuteld is, blijft gesloten.

Dynamic analysis voert het programma uit en kijkt mee, met een debugger, met een netwerkmonitor of met een tool als Frida die functies onderschept. Je ziet echte waarden, ook als ze pas tijdens het draaien ontsleuteld worden. Maar je ziet enkel het pad dat nu toevallig genomen wordt, en het programma kan merken dat je meekijkt. Onbetrouwbare bestanden voer je enkel uit in een geïsoleerde virtuele machine.

In de praktijk wissel je af. Statisch bouw je een vermoeden op: deze functie controleert vermoedelijk de licentie. Dynamisch toets je dat: zet een breekpunt en kijk.""",
["Statisch: alles zien, niet weten wat loopt; veilig",
 "Dynamisch: echte waarden, enkel het pad van nu; enkel in VM bij malware",
 "Afwisselen: vermoeden opbouwen, dan toetsen",
 "Examen: voor- en nadelen van beide",
 "→ De werkwijze"], kern=True))

A.append(slide('kb-werkwijze', 'De werkwijze in zes stappen',
    '<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px">'
    + card('1. Triage', 'Formaat, taal, compiler? Ingepakt?', size=36)
    + card('2. Oriëntatie', 'Strings, imports, exports, symbolen', size=36)
    + card('3. Inzoomen', 'Kies een aanknopingspunt, volg de **cross-references**', size=36)
    + card('4. Begrijpen', 'Pseudocode lezen, namen geven, hypothesen maken', size=36)
    + card('5. Toetsen', 'Debugger, testinvoer, herimplementatie vergelijken', size=36)
    + groen('6. Vastleggen', 'Wat is **waargenomen**, **afgeleid**, **onbekend**?', size=36)
    + '</div>' + spacer()
    + p('De moeilijkheid is zelden één functie lezen, wel weten **welke** functie je moet lezen.', 38, ROOD),
"""Hoe pak je het aan? In zes stappen. Eén, triage: wat voor bestand is dit, in welke taal gemaakt, en is het ingepakt? Twee, oriëntatie: lees de strings en de imports. Een programma dat netwerkfuncties importeert, doet iets met het netwerk.

Drie, inzoomen. Kies een aanknopingspunt, bijvoorbeeld de foutmelding ongeldige code, en vraag: welke functie gebruikt deze tekst? Dat heet een cross-reference. Zo spring je meteen naar de interessante plaats.

Vier, begrijpen: lees de pseudocode en geef functies een naam. Vijf, toetsen: klopt je vermoeden? Zes, vastleggen: wat heb je gezien, wat heb je afgeleid en wat weet je niet?

Die laatste stap lijkt administratie, maar ze is de kern van betrouwbaar werk. Onthoud ze, want REA is er volledig rond gebouwd.""",
["Triage → oriëntatie → inzoomen → begrijpen → toetsen → vastleggen",
 "Cross-reference: wie gebruikt deze string of functie?",
 "Stap 6: waargenomen / afgeleid / onbekend → kern van REA",
 "Examen: de zes stappen en wat je in elke stap doet",
 "→ Case: de zes stappen bij GTA Online"], kern=True))

A.append(slide('c-decomp', 'Ons C-programma, gedecompileerd',
    row(col(h3('Broncode', 36), code('''
int korting = 0;
if (klant->punten > 100)
    korting += 10;
if (strcmp(code, "AP-2026") == 0)
    korting += 25;
return korting;''', 'c', 28, kopie=voorbeeld('korting.c'))),
        col(h3('Hopper via REA, stripped binary', 36), code('''
if (arg0[0x2] <= 0x64) { r19 = 0x0; }
else { r19 = 0xa; }
r0 = strcmp(r8, "AP-2026");
r8 = r19 + 0x19;
if (r0 != 0x0) { r0 = r19; }
else { r0 = r8; }
return r0;''', 'c', 28)), gap=40)
    + ul(['Namen en types weg: de functie heet `sub_100000460`',
          '**De logica staat er volledig**: `0x64` = 100, `0xa` = 10, `0x19` = 25',
          '**De geheime code staat er letterlijk**',
          'Klein foutje: `arg0[0x2]` is `klant->punten` (8 bytes ver); Hopper kent de struct niet'], size=33),
"""Links de broncode, rechts wat Hopper teruggeeft voor de geoptimaliseerde en stripped binary. Een paar regels die registers bewaren, zijn weggelaten. We leggen ze regel per regel naast elkaar.

Eerst de namen. r0, r8 en r19 zijn registers, vakjes in de processor. De decompiler kent de oorspronkelijke namen niet en gebruikt dus die van de registers. arg0 is het eerste argument van de functie, bij ons klant. r8 bevat het tweede argument, code: dat staat in een van de weggelaten regels.

Regel 1 en 2: als arg0 met index 2 kleiner is dan of gelijk aan 0x64, dan wordt r19 nul, anders 0xa. Hexadecimaal 64 is 6 maal 16 plus 4, dus 100. Hexadecimaal a is 10. Bij ons stond er: groter dan 100, dan plus 10. De decompiler heeft de voorwaarde omgedraaid en de takken gewisseld. Het resultaat is identiek. r19 is dus onze variabele korting.

Waarom index 2? Een Klant begint met een pointer naar de naam, 8 bytes. Het veld punten staat dus op 8 bytes van het begin. Hopper kent de struct niet en doet alsof het een rij getallen van 4 bytes is. Index 2 maal 4 bytes is 8. Het adres klopt, de vorm is verzonnen.

Regel 3: strcmp van r8 en de tekst AP-2026. Het resultaat komt in r0, want op ARM staat een return value in het eerste register. De naam strcmp is bewaard omdat de functie in een andere bibliotheek zit en het systeem haar op naam moet vinden. En de geheime code staat er gewoon.

Regel 4: r8 wordt r19 plus 0x19, dus korting plus 25. Merk op dat die optelling altijd gebeurt, ook als de code fout is. De compiler rekent beide antwoorden uit en kiest daarna. Dat vermijdt een branch, en branches zijn traag als de processor ze fout voorspelt.

Regel 5 en 6: is r0 niet nul, dan klopte de code niet en blijft het r19. Anders nemen we r8, de versie met 25 erbij. Regel 7 geeft r0 terug.

Laat de zaal nu zelf de functie hernoemen: r19 wordt korting, r8 wordt met_code, arg0 met index 2 wordt punten. Na drie hernoemingen staat de originele functie er bijna. Dat is precies wat een reverse engineer doet.

De les: namen en types zijn weg, de logica en de geheime code niet. En pseudocode is een hypothese: ze mag vormen verzinnen zolang het gedrag klopt, en soms klopt zelfs dat niet.""",
["r0, r8, r19 = registers; arg0 = klant; r8 = code; r19 = korting",
 "Voorwaarde omgedraaid: > 100 werd <= 0x64 met takken gewisseld",
 "Index 2 × 4 bytes = 8 = offset van punten na de pointer naam",
 "r8 = r19 + 0x19 gebeurt altijd; daarna kiezen → geen jump nodig",
 "Oefening: hernoem r19, r8 en arg0[2] en de broncode staat er weer",
 "→ Deel 3: de moeilijkheden"], bron=EIGEN + '; REA 6.3.0 + Hopper'))

# ------------ moeilijkheden ------------
A.append(divider('div-moeilijk', 'Deel 3', 'De moeilijkheden', 'Wat gaat er verloren bij het compileren?',
"""Het C-voorbeeld leek gemakkelijk. Het was ook klein. In dit deel bekijken we wat er verloren gaat bij het compileren, en waarom een decompiler zich kan vergissen.""",
["C-voorbeeld was klein en gemakkelijk", "→ Wat gooit een compiler weg?"]))

A.append(slide('kb-verlies', 'Compileren is informatie weggooien',
    row(col(rood('Verdwijnt', size=40),
            ul(['Commentaar en opmaak', 'Namen van lokale variabelen', 'Types en structs (grotendeels)',
                'Function boundaries (inlining)', 'Abstracties: klassen, generics', 'Bestands- en modulestructuur'], size=36)),
        col(groen('Blijft', size=40),
            ul(['**Het gedrag**', 'Constanten: 100, 10, 25', 'Meestal de strings',
                'Oproepen naar het besturingssysteem', 'Namen van dynamische imports', 'Toegangspatronen in het geheugen'], size=36)), gap=56)
    + p('Veel bronprogramma\'s geven **dezelfde** machinecode: een decompiler geeft *een* programma dat past, niet *het* programma.', 35, ROOD),
"""Compileren is informatie weggooien. Links wat verdwijnt: commentaar, namen van lokale variabelen, de meeste types, function boundaries door inlining, en alle abstracties. Rechts wat blijft: het gedrag, altijd. De constanten, meestal de strings, en de oproepen naar het besturingssysteem.

Het gevolg is fundamenteel. Verschillende bronprogramma's kunnen exact dezelfde machinecode opleveren. De omgekeerde weg heeft dus geen uniek antwoord. Een decompiler geeft een programma dat past, niet het programma dat geschreven werd.

Een vergelijking: uit een gebakken taart kan je de ingrediënten afleiden, maar niet de handgeschreven notities in de marge van het recept.""",
["Verdwijnt: namen, types, commentaar, grenzen, abstracties",
 "Blijft: gedrag, constanten, strings, system calls",
 "Geen uniek antwoord: een programma, niet het programma",
 "Vergelijking: taart en notities in het recept",
 "Examen: wat verdwijnt en wat blijft, met voorbeelden",
 "→ Case: kan je toch hét programma terugvinden?"], kern=True))

A.append(slide('moeilijkheden', 'Zeven concrete moeilijkheden',
    tabel(['Moeilijkheid', 'Waarom?'],
          [['1. Code of data?', 'Staan door elkaar; exact bepalen is in het algemeen **undecidable**'],
           ['2. Function boundaries', 'Zonder symbolen moet de tool raden waar een functie begint en eindigt'],
           ['3. Types', 'Een registerwaarde: getal, adres of boolean?'],
           ['4. Optimalisaties', 'Inlining, samengevoegde takken; onze `if`\'s werden `csel`, zonder jump'],
           ['5. Indirect jumps', 'Functiepointers en vtables: het doel ken je pas tijdens het draaien'],
           ['6. Bibliotheekcode', 'Wat is eigen logica en wat is gewoon `printf`?'],
           ['7. Omvang', 'Tienduizenden functies: waar moet je kijken?']], [28, 72], 33),
"""Zeven moeilijkheden in het kort. Eén: code en data staan door elkaar. Op x86 zijn instructies verschillend van lengte. Begin je één byte te laat te lezen, dan lees je heel andere instructies. Exact bepalen wat code is, is in het algemeen undecidable.

Twee: waar begint een functie? Drie: types. Een waarde in een register kan een getal, een adres of een boolean zijn, en de processor maakt geen verschil. Vier: optimalisaties. In ons C-voorbeeld zijn de twee if's geen branches meer. De compiler gebruikte een conditional select, een instructie die één van twee waarden kiest.

Vijf: indirect jumps. Bij een functiepointer weet je pas tijdens het draaien waar je naartoe gaat. Zes en zeven horen samen: welke van de tienduizenden functies is interessant, en welke is gewoon bibliotheekcode?""",
["Code/data, function boundaries, types, optimalisaties, indirect jumps, bibliotheekcode, omvang",
 "Code van data scheiden: in het algemeen undecidable",
 "csel: kiest één van twee waarden zonder jump",
 "→ Case: dezelfde moeilijkheden bij static recompilation"]))

A.append(slide('decompilerfout', 'Als de decompiler zich vergist',
    row(groot_getal('46', 'instructies telt de Rust-functie `bereken_korting` in werkelijkheid'),
        groot_getal('4.028', 'regels pseudocode geeft Hopper voor diezelfde functie'), gap=60)
    + flow(card('Functie eindigt met `handle_error()`', size=32), card('Die keert **nooit** terug', size=32),
           rood('Hopper weet dat niet', 'leest gewoon verder: `main`, en nog veel meer', size=32))
    + spacer()
    + p('**Pseudocode is een hypothese van een tool.** Klopt er iets niet, ga terug naar de assembly.', 40, ROOD),
"""Een echt voorbeeld uit onze eigen proef. De Rust-versie van bereken_korting telt 46 instructies. Vragen we Hopper om de pseudocode, dan krijgen we meer dan vierduizend regels.

Hoe kan dat? Op het einde van de functie staat een oproep naar handle_error, voor het geval er geen geheugen meer is. Die functie keert nooit terug: ze stopt het programma. Hopper wist dat niet en nam aan dat de uitvoering gewoon verdergaat met de volgende instructie. Daar staat main, die op haar beurt andere functies oproept. Hopper plakte alles aan elkaar tot één reuzefunctie.

De disassembly was juist, de function boundary niet. De les: pseudocode is een hypothese van een tool. Klopt er iets niet, ga dan terug naar de assembly, want die staat dichter bij de waarheid. Dit geldt dubbel als een AI-agent met die pseudocode aan de slag gaat.""",
["46 instructies worden 4.028 regels pseudocode",
 "Oorzaak: handle_error keert nooit terug, Hopper leest verder",
 "Disassembly klopt, function boundary niet",
 "Les: pseudocode = hypothese; bij twijfel terug naar assembly",
 "→ Deel 4: welke talen?"], bron=EIGEN + '; REA 6.3.0 + Hopper'))

# ------------ talen ------------
A.append(divider('div-talen', 'Deel 4', 'Gemakkelijke en moeilijke talen', 'Waarom is een C#-programma bijna open en een Rust-programma niet?',
"""Nu de vraag waar het vaak over gaat: welke talen zijn gemakkelijk te decompileren en welke moeilijk? Het antwoord hangt minder af van de taal dan je denkt, en meer van wat je uiteindelijk levert.""",
["Minder de taal, meer wat je levert", "→ De vuistregel"]))

A.append(slide('kb-vuistregel', 'De vuistregel: drie vragen',
    row(card('1. Bytecode of machinecode?', 'Bytecode is gestructureerd en op een hoog niveau.', size=38),
        card('2. Hoeveel metadata?', 'Wat moet het platform bewaren om te werken? Namen, types, reflectie.', size=38),
        card('3. Hoeveel geoptimaliseerd en meegelinkt?', 'Inlining en static linking verdrinken de eigen code.', size=38), gap=32, align='stretch')
    + spacer()
    + p('Niet de **taal** bepaalt de moeilijkheid, wel **wat je levert**.', 46, ROOD)
    + p('C# als gewone assembly is heel gemakkelijk. Dezelfde C# met **NativeAOT** is machinecode.', 36)
    + spacer(),
"""De vuistregel bestaat uit drie vragen. Eén: lever je bytecode of machinecode? Bytecode is ontworpen voor een virtuele machine en staat dicht bij de broncode. Twee: hoeveel metadata moet het platform bewaren? De JVM en .NET moeten klassen laden, types controleren en reflectie ondersteunen. Daarvoor moeten de namen in het bestand staan, ze kunnen niet anders. Drie: hoeveel heeft de compiler geoptimaliseerd en meegelinkt?

Daaruit volgt dat dezelfde taal op twee plaatsen kan staan. C# als gewone .NET-assembly is heel gemakkelijk terug te lezen. Dezelfde C#, vooraf gecompileerd met NativeAOT, is machinecode, en dan zit je in een heel andere categorie.""",
["Drie vragen: bytecode/machinecode, metadata, optimalisatie en linken",
 "Niet de taal, wel wat je levert",
 "C# gewoon versus C# NativeAOT",
 "Examen: de drie vragen toepassen op een nieuw geval",
 "→ De ladder"], kern=True))

A.append(slide('kb-ladder', 'De ladder: van bijna open naar extreem',
    tabel(['Niveau', 'Voorbeelden', 'Waarom?'],
          [['1. Bijna open', 'Python (`.pyc`), Java, Kotlin, C#, gewone JavaScript', 'Bytecode met namen en types, of gewoon broncode'],
           ['2. Leesbaar, namen weg', 'Minified JS, Electron, Android met R8', 'Structuur en strings blijven'],
           ['3. Tussenin', 'WebAssembly, Unity IL2CPP, Objective-C, Swift, Go', 'Laag niveau, maar met metadata van de runtime'],
           ['4. Moeilijk', 'C en C++ (stripped)', 'Weinig metadata, wel goede tools'],
           ['5. Heel moeilijk', '**Rust** (stripped), zware C++-templates, NativeAOT, Haskell', 'Inlining, kopieën, static linking'],
           ['6. Extreem', 'Virtualized code (VMProtect, Themida)', 'Je ziet enkel een onbekende interpreter']], [22, 42, 36], 31)
    + p('Didactische vuistregel, geen meting. Binnen elk niveau zijn er uitzonderingen.', 30, '#595959'),
"""Dit is de ladder. Onderaan bij één staat wat bijna open is: Python, Java, Kotlin, C# en gewone JavaScript. Bij niveau twee blijft de structuur, maar de namen zijn vervangen door a, b en c. Denk aan minified JavaScript en Android-apps die door R8 gingen.

Niveau drie is interessant. Go, Swift, Objective-C en Unity leveren machinecode, maar hun runtime heeft namen nodig. Go bewaart functienamen voor stack traces, ook na het strippen. Unity IL2CPP levert een metadatabestand met alle originele namen mee. WebAssembly is laag niveau, maar heeft wel types en een duidelijke structuur.

Niveau vier is klassieke C en C++. Niveau vijf is waar Rust staat. En niveau zes is code die bewust omgezet is naar een eigen, onbekende bytecode. Dit is een vuistregel om te redeneren, geen meting.""",
["Zes niveaus, van Python/Java/C# tot virtualized code",
 "Go en Unity IL2CPP verraden namen via hun runtime",
 "Rust: niveau 5; VMProtect/Themida: niveau 6",
 "Vuistregel, geen meting",
 "Examen: talen plaatsen en motiveren",
 "→ Niveau 1 van dichtbij"], kern=True))

A.append(slide('bytecode', 'Niveau 1: bytecode verklapt bijna alles',
    row(col(h3('Java, met javap', 36), code('''
static int berekenKorting(
   Korting$Klant, java.lang.String);
  3: invokevirtual Klant.punten:()I
  6: bipush        100
  8: if_icmple     14
 11: iinc          2, 10
 15: ldc           "AP-2026"
 17: invokevirtual String.equals''', 'c', 27)),
        col(h3('Wat staat er nog in?', 36),
            ul(['**Java**: functie, klasse, veld, types, string',
                '**C#**: `BerekenKorting` en `AP-2026` staan letterlijk in de `.dll` van 6.656 bytes, zonder debugbestand',
                '**Python**: zelfs namen van lokale variabelen en regelnummers'], size=33),
            groen('Tools', 'CFR, Vineflower, JADX · ILSpy, dnSpyEx · `dis`, pycdc', size=31)), gap=48)
    + p('De virtuele machine **heeft die metadata nodig**: klassen laden, types controleren, reflectie.', 34, ROOD),
"""Dit is ons programma in Java-bytecode, getoond met javap, dat bij de JDK zit. Je hebt niet eens een decompiler nodig. De uitvoer is ingekort: de getallen links zijn posities in bytes, en waar er een gat is, zijn instructies weggelaten.

Eerst hoe je dit leest. De JVM is een stack machine, zoals WebAssembly. Instructies zetten waarden op een stapel of nemen ze eraf. Daarnaast zijn er genummerde vakjes voor lokale variabelen: vakje 0 is klant, vakje 1 is code, vakje 2 is korting.

De eerste twee regels zijn de signature. De naam berekenKorting en de types van beide parameters staan er voluit. Korting$Klant betekent: de klasse Klant binnen de klasse Korting.

Weggelaten op positie 0 tot 2: zet nul in vakje 2, dus int korting is 0, en leg de klant op de stapel.

Positie 3, invokevirtual Klant.punten: roep de methode punten op van de klant die op de stapel ligt. De haakjes betekenen geen parameters, de I betekent dat ze een int teruggeeft. Het aantal punten ligt nu op de stapel.

Positie 6, bipush 100: leg 100 op de stapel. Positie 8, if_icmple 14: vergelijk de twee bovenste gehele getallen, en spring naar positie 14 als het eerste kleiner is dan of gelijk aan het tweede. Ook hier is de voorwaarde omgedraaid: de compiler springt over het blok als de if niet klopt.

Positie 11, iinc 2, 10: verhoog vakje 2 met 10. Dat is korting plus-is 10. Op 14, weggelaten, komt code op de stapel.

Positie 15, ldc: load constant, leg de tekst AP-2026 op de stapel. Positie 17 roept String.equals op. Daarna volgt, weggelaten, hetzelfde patroon: klopt het niet, spring over de plus 25, en geef vakje 2 terug.

Vergelijk met de C-versie van daarstraks. Daar moesten we raden dat index 2 het veld punten was. Hier staat het er letterlijk. De decompiler moet bijna niets raden.

Bij C# is het niet anders: in onze dll van amper zes kilobyte staan BerekenKorting en AP-2026 letterlijk, zonder debugbestand. Bij Python staan zelfs de namen van lokale variabelen er nog in.

Is dat een ontwerpfout? Nee. Een virtuele machine moet klassen laden, types controleren en reflectie ondersteunen. Daarvoor heeft ze die namen nodig.""",
["Getallen links = byteposities; stack machine; vakje 0 klant, 1 code, 2 korting",
 "3: punten() op de stapel · 6: 100 erbij · 8: spring naar 14 als <=",
 "11: vakje 2 += 10 · 15: tekst op de stapel · 17: equals",
 "()I = geen parameters, geeft int terug; Korting$Klant = geneste klasse",
 "Verschil met C: geen arg0[2], het veld heet gewoon punten",
 "→ Case: Minecraft, bytecode met obfuscation"], bron=EIGEN + '; JDK 21, .NET 10, Python 3.15'))

A.append(slide('meting', 'Niveau 4 tegen 5: C en Rust gemeten',
    tabel(['Build', 'Bestand (bytes)', 'Machinecode', 'Symbolen (nm)', '.rs-paden', 'AP-2026'],
          [['C, -O2', '33.568', '180', '6', '0', 'zichtbaar'],
           ['C, stripped', '33.544', '180', '4', '0', 'zichtbaar'],
           ['Rust, debug', '500.584', '227.516', '963', '63', 'zichtbaar'],
           ['Rust, opt-level 3', '489.952', '221.436', '881', '56', '**weg**'],
           ['Rust, stripped', '359.840', '221.436', '72', '56', '**weg**'],
           ['Rust, strip + LTO + abort', '302.560', '203.536', '68', '54', 'zichtbaar']], [28, 16, 15, 17, 12, 12], 31)
    + p('**1.200× meer machinecode** voor dezelfde logica. Hopper: **5** procedures (C) tegenover **711** (Rust).', 36, ROOD)
    + p('C linkt libc dynamisch, Rust linkt std statisch: een deel van het verschil is die keuze, niet de taal.', 30, '#595959'),
"""Hier is de meting. Het C-programma telt 180 bytes machinecode. De stripped Rust-versie 221.436 bytes. Dat is meer dan twaalfhonderd keer zoveel voor exact dezelfde logica. Hopper vindt vijf procedures in de C-versie, waarvan drie gewoon verwijzingen naar de C-bibliotheek, en 711 in de Rust-versie.

Microsoft zag hetzelfde patroon. In hun proef met een kleine downloader had de C++-versie minder dan honderd functies en minder dan twintig kilobyte, de Rust-versie bijna tienduizend functies en meer dan drie megabyte.

Wees eerlijk over de oorzaak. C linkt zijn bibliotheek hier dynamisch, Rust linkt statisch. Een deel van het verschil komt van die keuze en niet van de taal zelf.

Kijk nu naar de laatste kolom. Daar gebeurt iets vreemds. In sommige Rust-builds is de geheime code verdwenen. En in de strengste build is ze weer terug.""",
["180 bytes tegenover 221.436 bytes: meer dan 1.200×",
 "5 tegenover 711 procedures",
 "Microsoft: < 100 functies / < 20 KB (C++) tegenover bijna 10.000 / > 3 MB (Rust)",
 "Nuance: dynamisch versus static linking",
 "Laatste kolom: de string verdwijnt, en komt terug",
 "→ Hoe verdwijnt een string?"], bron=EIGEN + '; Microsoft RIFT (27/06/2025)'))

A.append(slide('string-weg', 'De string die verdween',
    code('''
if (r3 == 0x7) {                          // lengte is 7?
    r10 = r8 + 0x19;                      // korting + 25
    if ((*(int32_t *)r2 ^ 0x322d5041      // "AP-2"
       | *(int32_t *)(r2 + 0x3) ^ 0x36323032) == 0x0)   // "2026"
        r8 = r10;
}''', 'c', 31)
    + row(col(ul(['Rust kent de **lengte** (7 bytes) en vergelijkt met **twee getallen** die overlappen',
                  '`strings` en REA\'s `search_strings`: **0 resultaten**',
                  'Wie de code **leest**, vindt het wel'], size=34)),
          col(rood('Een lege zoekopdracht is geen bewijs van afwezigheid', 'Het programma controleert exact deze code.', size=34),
              card('Optimalisatie is geen beveiliging', 'In de strengste build staat de string er weer.', size=34)), gap=48),
"""Dit is de pseudocode van de Rust-versie, het stuk dat de code controleert. Het commentaar rechts hebben wij toegevoegd. We ontleden het regel per regel.

Eerst de registers. Een &str is in Rust een paar: een adres en een lengte. r2 bevat het adres van de ingegeven tekst, r3 de lengte, en r8 de korting tot nu toe.

Regel 1: is r3 gelijk aan 7? AP-2026 telt zeven tekens. Is de lengte anders, dan kan de code nooit kloppen en hoeft er niets vergeleken te worden. In C zou dat niet zo kunnen: daar ken je de lengte pas als je de nulbyte vindt.

Regel 2: r10 wordt r8 plus 0x19, korting plus 25. Net als bij C wordt het antwoord vooraf berekend, voor het geval dat.

Regel 3 doet drie dingen. r2 is een adres. int32_t met een sterretje ervoor betekent: lees de 4 bytes op dat adres als één geheel getal. Het dakje is XOR: het geeft per bit een 1 waar twee getallen verschillen. Zijn ze volledig gelijk, dan is het resultaat nul.

Waar komt 0x322d5041 vandaan? Schrijf de tekst als bytes: A is 41, P is 50, streepje is 2d, 2 is 32, 0 is 30, 2 is 32, 6 is 36. De eerste vier bytes zijn 41 50 2d 32. Een little-endian processor leest de laagste byte eerst, dus het getal is 32 2d 50 41. Lees het achterstevoren en je hebt AP-2.

Regel 4: hetzelfde op r2 plus 3, dus vanaf het vierde teken. Daar staan 32 30 32 36, achterstevoren 36 32 30 32. Dat is de tekst 2026.

Waarom plus 3 en niet plus 4? Vier plus vier is acht, maar we hebben maar zeven bytes. Een byte verder lezen mag niet, want dat geheugen is niet van ons. De compiler laat de twee blokken daarom overlappen: de 2 op positie 3 wordt twee keer gecontroleerd. Dat kost niets.

De verticale streep is OR. Ze combineert beide verschillen. Het geheel is enkel nul als beide XOR's nul zijn, dus als alle zeven bytes kloppen. Eén vergelijking in plaats van zeven. Dan pas, op regel 5, wordt r8 de korting met 25 erbij.

Laat de zaal dit zelf doen: plak 0x36323032 in een hex-naar-tekstomzetter en draai het resultaat om.

Het gevolg: strings zoekt opeenvolgende leesbare tekens en vindt niets. De letters staan in de machinecode zelfs niet naast elkaar, want ARM laadt zo'n getal in twee helften. REA's search_strings vindt evenmin iets.

Twee lessen. Een lege zoekopdracht is geen bewijs dat iets er niet is. En een optimalisatie is geen beveiliging: de programmeur heeft dit niet gevraagd, en in de strengste build, met LTO, staat de string er weer gewoon in.""",
["&str = adres (r2) + lengte (r3); r8 = korting; eerst lengte == 7",
 "Lees 4 bytes als één getal; XOR = 0 als gelijk; OR combineert beide",
 "41 50 2d 32 → little-endian 0x322d5041 (AP-2); 32 30 32 36 → 0x36323032 (2026)",
 "+3 i.p.v. +4: zeven bytes, dus de blokken overlappen op één byte",
 "Oefening: decodeer 0x36323032 zelf",
 "→ Waarom is Rust zo moeilijk?"], bron=EIGEN + '; commentaar toegevoegd'))

A.append(slide('kb-rust-moeilijk', 'Waarom Rust moeilijk is, en wat het toch verraadt',
    row(col(rood('Moeilijk door', size=38),
            ul(['**Static linking** van std en crates', '**Monomorphization**: kopieën per type', '**Inlining** van iterators en closures',
                '**Geen stabiele ABI**: `&Klant` werd gewoon het getal `punten` in een register',
                '**Strings zonder eindnul**: (adres, lengte)', '**Enums**: `-1` betekent hier "Ok"', '**Panic- en drop-paden** die niemand schreef'], size=32)),
        col(groen('Verraadt zich door', size=38),
            ul(['**Symbolen**, zolang je niet stript: `_RNvCs…7korting15bereken_korting`',
                '**Panic-paden**: `/rustc/58cf8f9c…/library/core/src/cell/once.rs` → exacte compiler',
                '**Crate-namen en versies** in paden',
                '**Exports trie** (macOS): ± 280 std-namen blijven na `strip`',
                '**Vergelijkbaarheid**: bouw dezelfde crates en streep ze weg'], size=32)), gap=56),
"""Links waarom Rust moeilijk is. Veel herken je uit deel één: static linking, kopieën per type, inlining. Daar komt bij dat Rust geen stabiele afspraak heeft over hoe argumenten doorgegeven worden. In ons voorbeeld is de klant als parameter zelfs volledig verdwenen: de compiler gaf gewoon het getal punten door in een register. Strings eindigen niet op een nul, waardoor C-tools ze aan elkaar plakken. En voor het resultaat betekent min één in het eerste veld dat het gelukt is.

Rechts wat Rust verraadt. Zolang je niet stript, zijn de symbolen leesbaar: je ziet korting en bereken_korting staan. De panic-paden bevatten de exacte commit van de compiler, en bij libraries vaak ook naam en versie. Op macOS bleven na het strippen zelfs een tweehonderdtachtigtal namen uit de standaardbibliotheek staan, in een aparte tabel die nm niet toont maar Hopper wel leest.

En dat alles samen geeft een aanval. Ken je compiler en crates, dan kan je ze zelf bouwen, en de bibliotheekfuncties herkennen en wegstrepen. Dat is precies wat RIFT van Microsoft doet.""",
["Moeilijk: statisch, kopieën, inlining, geen stabiele ABI, strings, enums, extra paden",
 "Verraadt: symbolen, panic-paden met compilercommit, crates, exports trie",
 "RIFT (Microsoft): zelfde compiler en crates bouwen, herkennen, wegstrepen",
 "Examen: drie oorzaken en drie verraders",
 "→ Wat zegt onderzoek?"], kern=True, bron=EIGEN + '; Microsoft RIFT'))

A.append(slide('onderzoek-talen', 'Wat zegt onderzoek over talen?',
    row(groot_getal('47%', 'van de teruggewonnen **C**-code werkt ook correct'),
        groot_getal('1–13%', 'bij **niet-C**-talen, hoewel veel wel compileert (Rust 68%, C++ 94%)'), gap=60)
    + p('**Compileren is niet hetzelfde als kloppen.**', 42, ROOD)
    + ul(['**SoK** (okt. 2026): 45.000 stalen, LLM\'s die broncode reconstrueren. Vaak faalt al de **function signature**',
          '**Decompiling Rust** (Toronto, juli 2025): generics, traits en error handling doen de kwaliteit dalen. Beperking: 5 kleine programma\'s, één oude Ghidra, preprint',
          'De tools halen in: **IDA 9.5** (26/10/2026) herkent Rust zonder debuginfo en kent de Rust-ABI op o.a. ARM64'], size=33),
"""Wat zegt onderzoek? Een overzichtsstudie van oktober 2026 testte met vijfenveertigduizend stalen hoe goed taalmodellen broncode kunnen reconstrueren. Voor andere talen dan C compileert het resultaat vaak: voor Rust in 68 procent van de gevallen, voor C++ zelfs 94. Maar het werkt ook echt correct in slechts 1 tot 13 procent, tegenover 47 procent voor C. Onthoud die zin: compileren is niet hetzelfde als kloppen.

Een studie uit Toronto keek specifiek naar Rust en vond dat generics, traits en error handling de kwaliteit sterk doen dalen. Wees daar voorzichtig mee: vijf kleine programma's, een oude versie van Ghidra, deels subjectieve scores, en een preprint die nog onafgewerkte passages bevat.

En de tools staan niet stil. IDA 9.5 van oktober 2026 herkent Rust-binaries zonder debuginformatie. De ladder is dus een momentopname.""",
["SoK: C 47% correct, niet-C 1–13%, hoewel veel compileert",
 "Compileren ≠ kloppen",
 "Toronto-studie: klein, oud, preprint → voorzichtig",
 "IDA 9.5: betere Rust-ondersteuning; ladder = momentopname",
 "→ Deel 5: wat kan je ertegen doen?"],
 bron='arXiv 2610.11556; arXiv 2507.18792; Hex-Rays (IDA 9.5)'))
