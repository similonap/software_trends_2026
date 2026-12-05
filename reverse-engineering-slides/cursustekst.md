# Reverse engineering: van machinecode terug naar betekenis

**Cursustekst bij de les voor het vak Software Trends (AP Hogeschool, Toegepaste Informatica)**
Academiejaar 2026–2027 · stand van zaken: november 2026

---

## Leerdoelen en lesplan

Na deze les kan je:

1. de basisbegrippen van Rust uitleggen (ownership, borrowing, `Option`/`Result`, generics, panics) en zeggen wat ervan overblijft in de binary;
2. het verschil beschrijven tussen disassembleren en decompileren, en tussen static en dynamic analysis;
3. uitleggen welke informatie een compiler weggooit en waarom een decompiler dus nooit "de" broncode teruggeeft;
4. programmeertalen rangschikken van gemakkelijk naar moeilijk te decompileren, en die rangschikking motiveren;
5. beschermingstechnieken beoordelen en uitleggen waarom geen enkele techniek reverse engineering onmogelijk maakt;
6. het juiste gereedschap kiezen voor een gegeven bestand;
7. uitleggen hoe REA (*Reverse Engineer Anything*) werkt, welke tools het gebruikt en wat het bewijst en niet bewijst;
8. black-box en white-box reverse engineering onderscheiden, clean room design uitleggen en de nieuwe vragen benoemen die een clean room met AI-agents oproept;
9. kritisch omgaan met claims over AI en reverse engineering, en de juridische grenzen benoemen.

**Voorkennis.** Je kan programmeren in minstens één taal. Voorkennis van Rust, C of assembly is niet nodig.

**Drie soorten slides.** Slides met het woord *Kernbegrip* rechtsboven bevatten examenstof. Slides met een blauw label **CASE** tonen een begrip in de praktijk, vooral met voorbeelden uit games en uit software van Adobe. De andere slides geven context of trends. Cases en trends zijn geen examenstof, het begrip dat ze illustreren wel. In deze tekst staan de cases in kaders die beginnen met *Case*.

| Deel | Onderwerp | Richttijd | Kernvraag |
|---|---|---|---|
| 1 | De basis van Rust | 14 min | Wat belooft Rust, en wat doet de compiler ermee? |
| 2 | Wat is reverse engineering? | 10 min | Hoe ga je van bytes naar betekenis? |
| 3 | De moeilijkheden | 12 min | Wat gaat er verloren bij het compileren? |
| 4 | Welke talen zijn gemakkelijk, welke moeilijk? | 14 min | Waarom is een C#-programma bijna open en een Rust-programma niet? |
| 5 | Wat kan je ertegen doen? | 10 min | Welke verdediging helpt waartegen? |
| 6 | Waarom is het zo moeilijk tegen te gaan? | 8 min | Waarom wint de aanvaller uiteindelijk? |
| 7 | De klassieke tooling | 10 min | Welk gereedschap voor welk bestand? |
| 8 | Trend: REA, reverse engineer anything | 18 min | Wat doet REA eigenlijk allemaal? |
| 9 | Trend: AI-agents als reverse engineers | 10 min | Hoe goed zijn ze echt? |
| 10 | Trend: black-box reverse engineering met AI | 10 min | Kan je een programma nabouwen zonder erin te kijken? |
| 11 | Wet, ethiek en conclusie | 8 min | Wat mag? |

De case-slides, samen met de praktijkblokken over GTA VI (tussen deel 6 en 7) en Adobe (tussen deel 7 en 8), voegen ongeveer 45 minuten toe. Is de tijd krap, dan kan je ze overslaan zonder dat het verhaal breekt; begin dan bij de cases die het dichtst bij je publiek liggen.

### Het lopende voorbeeld

De hele les gebruikt één klein programma, geschreven in vijf talen. Een klant met meer dan 100 punten krijgt 10% korting. Wie de code `AP-2026` kent, krijgt er 25% bij.

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { const char *naam; int punten; } Klant;

__attribute__((noinline))
int bereken_korting(const Klant *klant, const char *code) {
    int korting = 0;
    if (klant->punten > 100) korting += 10;
    if (strcmp(code, "AP-2026") == 0) korting += 25;
    return korting;
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
    Klant klant = { "Noor", atoi(argv[1]) };
    printf("%s krijgt %d%% korting\n", klant.naam, bereken_korting(&klant, argv[2]));
    return 0;
}
```

De vraag doorheen de les: **kan iemand die enkel het gecompileerde bestand heeft, deze regel en deze code terugvinden?** Alle metingen en decompilaties van dit voorbeeld zijn zelf uitgevoerd op 30 november en 1 december 2026 (macOS op ARM64, rustc 1.99.1, Apple clang 21, .NET 10, JDK 21, Python 3.15, REA 6.3.0 met Hopper). De broncode en het meetscript staan in `bron/voorbeelden/`. Eén klein programma op één platform bewijst geen algemene wet: het is een illustratie.

---

## Deel 1: De basis van Rust

*Kernvraag: wat belooft Rust, en wat doet de compiler ermee?*

Waarom beginnen met Rust? Omdat het een **moeilijk geval** is voor reverse engineers, en omdat malware-auteurs en gewone bedrijven er allebei meer mee doen. Om te begrijpen *waarom* een Rust-binary moeilijk leest, moet je weten welke taalbegrippen de compiler moet vertalen.

### Wat is Rust?

**Rust** is een gecompileerde systeemtaal met statische types die **memory safety** garandeert **zonder garbage collector**. In C en C++ beheert de programmeur het geheugen zelf: vergeten vrij te geven geeft een lek, twee keer vrijgeven of nog gebruiken na het vrijgeven geeft een beveiligingslek. In Java of C# ruimt een garbage collector op tijdens het draaien. Rust kiest een derde weg: de **compiler** controleert vooraf wie eigenaar is van welk stuk geheugen.

| | C / C++ | Java / C# | Rust |
|---|---|---|---|
| Wie ruimt op? | De programmeur | Garbage collector, tijdens het draaien | De compiler voegt het opruimen toe |
| Fout geheugengebruik | Compileert meestal gewoon | Voorkomen door de runtime | **Compile error** (in veilige code) |
| Runtime nodig? | Nee (wel libc) | Ja (JVM, CLR) | Nee (std wordt meegelinkt) |
| Uitvoer | Machinecode | Bytecode + metadata | Machinecode |

### Ownership

Elke waarde in Rust heeft precies één **owner**. Verdwijnt de owner uit de scope, dan wordt de waarde opgeruimd (*drop*).

```rust
fn main() {
    let a = String::from("Noor");
    let b = a;        // move: b is owner
    println!("{a}");  // compile error E0382
}
```

Bij eenvoudige types zoals `i32` wordt gekopieerd in plaats van verhuisd.

### Borrowing en lifetimes

Wil je een waarde gebruiken zonder owner te worden, dan **leen** je ze. De regel: je mag ofwel **veel lezers** (`&T`, *immutable references*), ofwel **één schrijver** (`&mut T`, *mutable reference*) hebben, nooit allebei tegelijk. De **borrow checker** controleert dat, en ook dat een reference nooit langer leeft dan wat ze aanwijst (de **lifetime**).

```rust
fn main() {
    let mut s = String::from("Noor");

    let r1 = &s;
    let r2 = &s;            // ✅ meerdere lezers mogen
    println!("{r1} {r2}");  // laatste gebruik r1, r2

    let w = &mut s;         // ✅ mag: lezers zijn klaar
    w.push_str(" Peeters");

    let r3 = &s;
    let w2 = &mut s;        // ❌ E0502: r3 nog nodig
    println!("{r3}");
}
```

Een borrow duurt tot zijn **laatste gebruik**, niet tot het einde van het blok (*non-lexical lifetimes*). Daarom mag `w`: `r1` en `r2` worden daarna niet meer gebruikt. `w2` mag niet, want `r3` wordt erna nog gelezen. De compiler weigert met fout **E0502** (*cannot borrow `s` as mutable because it is also borrowed as immutable*). Haal je de laatste `println!` weg, dan compileert het wel.

> **Belangrijk voor deze les.** Ownership, borrowing en lifetimes bestaan **enkel tijdens het compileren**. In de binary staat een `&Klant` als een gewoon adres. Wat wel zichtbaar blijft, zijn de *gevolgen*: automatisch toegevoegde oproepen om geheugen vrij te geven.

### Structs, enums, `Option` en `Result`

Rust heeft geen `null` en geen exceptions voor gewone fouten. In de plaats daarvan:

```rust
// Al in Rust ingebouwd, dus niet zelf overnemen:
// enum Option<T> { None, Some(T) }        // misschien een waarde
// enum Result<T, E> { Ok(T), Err(E) }     // gelukt, of een fout
```

Een **enum** in Rust kan per variant andere gegevens bevatten. Met `match` behandel je elke variant; de compiler eist dat je er geen vergeet. De operator `?` betekent: is het een fout, stop dan hier en geef ze door.

```rust
struct Klant { punten: i32 }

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
}
```

In de binary bestaat er geen "enum". De compiler kiest een geheugenindeling met een **discriminant** die zegt welke variant het is, en gebruikt liefst een waarde die toch niet kan voorkomen (**niche optimization**). `Option<&T>` is bijvoorbeeld even groot als een pointer: het adres 0 betekent `None`.

### Wat doet de compiler met jouw functies?

Je verwacht dat de functies die je schrijft ook in het gecompileerde bestand zitten. Dat is niet zo. Drie dingen veranderen:

| | Jij schrijft | In de binary staat | Vergelijk met |
|---|---|---|---|
| **Generics** | Eén functie voor elk type | Meerdere kopieën, één per type | Eén koekjesvorm, veel koekjes |
| **Inlining** | Twee functies | Eén functie, samengesmolten | De saus in het recept zelf schrijven in plaats van "zie p. 12" |
| **Panics** | Geen foutcontrole | Wel een controle en een foutmelding | Een vangnet dat de bouwer er zelf bij hangt |

### Generics en monomorphization

Met **generics** schrijf je een functie één keer voor veel types. `T` is een type parameter. De eisen achter de dubbele punt zijn **traits** (te vergelijken met interfaces): `PartialOrd` betekent dat je waarden kan vergelijken, `Copy` dat ze gewoon gekopieerd mogen worden.

```rust
#[inline(never)]
fn grootste<T: PartialOrd + Copy>(a: T, b: T) -> T {
    if a > b { a } else { b }
}

fn main() {
    println!("{}", grootste(3, 7));      // T = i32
    println!("{}", grootste(2.5, 1.5));  // T = f64
    println!("{}", grootste('a', 'z'));  // T = char
}
```

De uitvoer is `7`, `2.5` en `z`. In de debug-build toont `nm` **drie** functies `grootste`, die verschillen in één letter achteraan: `l` (i32), `d` (f64) en `c` (char). De compiler maakt per gebruikt type een aparte kopie: dat heet **monomorphization**. Dat moet, want de processor vergelijkt gehele getallen (`subs`) anders dan floats (`fcmp`). In de release-build vinden we er **nul**: alle invoer ligt vast, dus rekende de compiler de antwoorden zelf al uit.

Voor de reverse engineer lijken die kopieën op elkaar, maar niets zegt dat ze ooit één functie waren. Het alternatief is `dyn Trait`: één functie, waarbij de keuze tijdens het draaien gebeurt via een tabel met functie-adressen (**vtable**).

### Inlining

Een functie oproepen kost tijd: argumenten klaarzetten, springen, terugkeren. Bij **inlining** zet de compiler de inhoud van de functie rechtstreeks op de plaats van de oproep.

```rust
fn met_bonus(punten: i32) -> i32 { punten + 10 }

#[inline(never)]
fn totaal(punten: i32) -> i32 { met_bonus(punten) * 2 }

fn main() {
    let punten = std::env::args().count() as i32;
    println!("{}", totaal(punten));  // 22
}
```

1. Jouw code: `met_bonus(punten) * 2`
2. Na inlinen: `(punten + 10) * 2`
3. Na vereenvoudigen: `punten * 2 + 20`

De volledige functie `totaal` in de release-build (uitleg door ons toegevoegd):

```
lsl w8, w0, #1      # w8 = punten * 2   (bits één plaats naar links)
add w0, w8, #0x14   # resultaat = w8 + 20
ret
```

`met_bonus` staat niet meer in de binary, en **het getal 10 ook niet**. Een decompiler ziet enkel `punten * 2 + 20`. Dat is juist, maar de bedoeling (10 bonuspunten, daarna verdubbelen) is niet meer met zekerheid terug te vinden.

Ook ketens van **iterators** en **closures** smelten samen. Dit programma bevat een keten en een gewone loop:

```rust
#[inline(never)]
fn met_iterator(punten: &[i32]) -> i32 {
    punten.iter().filter(|p| **p > 100).sum()
}

#[inline(never)]
fn met_lus(punten: &[i32]) -> i32 {
    let mut som = 0;
    for p in punten {
        if *p > 100 { som += *p; }
    }
    som
}

fn main() {
    let punten = [50, 150, 200];
    println!("{}", met_iterator(&punten));  // 350
    println!("{}", met_lus(&punten));       // 350
}
```

In onze meting gaven beide functies **exact dezelfde** machine-instructies. Rust noemt dat *zero-cost abstractions*: gratis voor de ontwikkelaar, spoorloos voor de reverse engineer.

### Panics

Een **panic** is de manier waarop Rust stopt bij een programmeerfout. (Voor fouten die je verwacht, gebruik je `Result`.)

```rust
#[inline(never)]
fn kies(punten: &[i32], i: usize) -> i32 {
    punten[i]
}

fn main() {
    let punten = [50, 150, 200];
    let i = std::env::args().count() + 4;  // 5
    println!("{}", kies(&punten, i));
}
```

De lijst heeft posities 0 tot 2 en we vragen positie 5. Het programma stopt met:

```
thread 'main' panicked at panic.rs:3:5:
index out of bounds: the len is 3 but the index is 5
```

Nergens in de broncode staat die controle: de compiler voegde ze toe. In de machinecode van `kies` vind je `cmp x1, #0x2` (is de positie hoger dan 2?) en een jump naar `panic_bounds_check`, een functie die nooit terugkeert. In C zou hetzelfde programma gewoon verder lezen in ander geheugen (een *out-of-bounds read*).

De keerzijde: de melding heeft een bestandsnaam nodig, en dus staat `panic.rs` **ook na strippen** nog als tekst in de binary. Strippen verwijdert namen van functies, geen gewone tekst. Elke panic verraadt zo iets over de structuur van het project (zie deel 4).

### Van broncode naar binary: een keten van vertalers

Een processor kent enkel heel kleine opdrachten: zet een getal klaar, vergelijk, spring. De afstand tot Rust is te groot voor één stap, dus vertaalt de compiler in stappen. Elke tussenstap (een *intermediate representation*, IR) is eenvoudiger dan de vorige en staat dichter bij de machine.

| Stap | Wat gebeurt er? | Wat verdwijnt er? |
|---|---|---|
| **Broncode** | Wat jij schrijft | |
| **HIR** (*high-level IR*) | Handige schrijfwijzen worden uitgeschreven; type checking | `for`, `while` of `loop`? |
| **MIR** (*mid-level IR*) | Basic blocks en jumps; hier werkt de borrow checker | De `if` |
| **LLVM IR** | Gedeelde IR (ook van clang en Swift); optimalisatie | De vorm van je code |
| **Machinecode** | Instructies voor één soort processor | Alle woorden |
| **Binary** | De linker plakt alles samen met de bibliotheken | De grens tussen jouw code en `std` |

**HIR: alles voluit.** Een `for` is *syntactic sugar*: een handige schrijfwijze die je ook met andere bouwstenen kan maken.

```rust
fn main() {
    for x in 0..3 {
        println!("{x}");
    }
}
```

Vereenvoudigd maakt de compiler daarvan (dezelfde uitvoer):

```rust
fn main() {
    let mut iter = (0..3).into_iter();
    loop {
        match iter.next() {
            None => break,
            Some(x) => println!("{x}"),
        }
    }
}
```

**Het programma dat we verder volgen:**

```rust
#[inline(never)]
fn korting(punten: i32) -> i32 {
    if punten > 100 { 10 } else { 0 }
}

fn main() {
    let punten = std::env::args().count() as i32 * 150;
    println!("{}", korting(punten));  // 10
}
```

**MIR: basic blocks en jumps** (ingekort). `_1` is het argument, `_0` het resultaat, `bb` een *basic block*: een rijtje opdrachten dat altijd volledig loopt, met op het einde een jump. Teken je de blokken met pijlen, dan krijg je een **control-flow graph**. Omdat elk pad nu een pijl is, kan de borrow checker zien tot waar een borrow loopt.

```
bb0: {
    _2 = Gt(_1, 100);        // _1 = punten
    switchInt(_2) -> [0: bb2, otherwise: bb1];
}
bb1: { _0 = 10; goto -> bb3; }
bb2: { _0 = 0;  goto -> bb3; }
bb3: { return; }             // geeft _0
```

**LLVM IR** (ingekort). Zonder optimalisatie herken je de vier blokken nog. `icmp sgt` betekent *is groter dan*, `br` *spring*, `store` en `load` schrijven en lezen het geheugen:

```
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
  ret i32 %0
```

Na de optimalisatie blijven drie regels over, zonder jump. `select` kiest de eerste waarde als de voorwaarde waar is, anders de tweede:

```
  %_2 = icmp sgt i32 %punten, 100
  %.  = select i1 %_2, i32 10, i32 0
  ret i32 %.
```

**Machinecode.** Links wat de processor leest, in het midden hetzelfde als assembly:

| Bytes (hex) | Assembly | In gewone taal |
|---|---|---|
| `52800148` | `mov w8, #0xa` | Zet 10 klaar in register w8 |
| `7101901f` | `cmp w0, #0x64` | Vergelijk punten (w0) met 100 |
| `1a9fc100` | `csel w0, w8, wzr, gt` | Groter? Dan w8 (10), anders wzr (altijd 0) |
| `d65f03c0` | `ret` | Klaar, het antwoord staat in w0 |

**De linker** voegt jouw functies samen met de code van crates (bibliotheken) en de standaardbibliotheek. Rust linkt standaard **statisch**: die code zit mee in jouw bestand. Daarom telt ons kortingsprogramma meer dan 220.000 bytes machinecode.

### Wat doet `strip`?

Een **symbool** is een naamkaartje: "op dit adres begint `bereken_korting`". De processor heeft het niet nodig, een debugger en een reverse engineer wel. Probeer het zelf:

```bash
rustc -O korting.rs -o met
rustc -O -C strip=symbols korting.rs -o zonder

nm met    | grep bereken_korting
nm zonder | grep bereken_korting
```

| | Met symbolen | Stripped |
|---|---|---|
| `bereken_korting` te vinden? | ja | nee |
| Regels van `nm` | 881 | 72 |
| Bestand | 489.960 bytes | 359.840 bytes |
| Machinecode | 221.436 bytes | 221.436 bytes (identiek) |

Strippen verandert **geen enkele instructie**: het haalt de naamkaartjes van de deuren, de kamers blijven staan. `cargo build --release` stript standaard **niet**; je zet zelf `strip = "symbols"` in `Cargo.toml`. De andere instellingen (LTO, `panic = "abort"`) komen terug in deel 5.

**Kernpunt.** Rust bewijst tijdens het compileren dat het geheugen veilig gebruikt wordt. Die bewijzen verdwijnen daarna. Wat overblijft is sterk geoptimaliseerde machinecode, vermengd met gekopieerde generieke functies en een statisch meegelinkte bibliotheek.

---

> **Case: strip vergeten, hoe Diablo terugkwam.** Diablo (Blizzard, 1996) werd nooit officieel als broncode vrijgegeven. Maar de Japanse PlayStation-versie (1998) bevatte per ongeluk een symboolbestand met bestandsnamen, functies, structs en variabelen, en in de pc-versie zat een debugbuild verstopt. Daarmee hoefden fans namen en types niet te raden, maar konden ze die opzoeken. Het project *Devilution* reconstrueerde de broncode, zo precies dat de oude Microsoft-compiler er een byte-identieke Diablo 1.09b van maakt; *DevilutionX* is de moderne port (spelbestanden uit je eigen exemplaar nodig). **Les:** één vergeten `.pdb`, `.dSYM` of source map maakt al je strippen ongedaan.

## Deel 2: Wat is reverse engineering?

*Kernvraag: hoe ga je van bytes naar betekenis?*

### Definitie

**Reverse engineering** is het onderzoeken van een afgewerkt product om te begrijpen **hoe het werkt**, zonder (volledige) toegang tot het ontwerp of de broncode. Het doel is *begrip*. Broncode terugkrijgen is hoogstens een middel.

### Waarom doen mensen dat?

| Doel | Voorbeeld |
|---|---|
| Malware-analyse | Wat doet dit verdachte bestand, en waar stuurt het gegevens naartoe? |
| Kwetsbaarheden zoeken | Zit er een lek in deze router-firmware? |
| Patch diffing | Wat heeft de leverancier stil gerepareerd? |
| Interoperabiliteit | Een ander programma met een ongedocumenteerd formaat laten samenwerken |
| Onderhoud | De broncode van een 20 jaar oud programma is kwijt |
| Bewaring | Een oud spel laten draaien op nieuwe hardware |
| Controle | Doet deze app wat de privacyverklaring belooft? |
| Misbruik | Licenties omzeilen, cheats, namaak |

Dezelfde techniek dient dus verdediging en aanval. Deel 11 behandelt wat mag.

### De lagen

| Laag | Voorbeeld | Gereedschap |
|---|---|---|
| Broncode | `if (punten > 100)` | editor |
| Bytecode (soms) | `if_icmple 14` | bytecode-decompiler |
| Pseudocode | `if (arg0[0x2] <= 0x64)` | **decompiler** |
| Assembly | `cmp w9, #0x64` | **disassembler** |
| Machinecode | bytes | hex-editor |

- Een **disassembler** zet machinecode om naar assembly. Dat is bijna een één-op-één vertaling.
- Een **decompiler** probeert er een hogere taal van te maken (meestal C-achtige **pseudocode**). Dat is geen vertaling maar een **reconstructie**: hij raadt types, variabelen en structuur.

### Statisch en dynamisch

**Static analysis** leest het bestand zonder het uit te voeren: strings, imports, assembly, pseudocode. Ze kan alle code bekijken, maar weet niet welke echt uitgevoerd wordt.

**Dynamic analysis** voert het programma uit en kijkt mee: debugger, netwerkverkeer, system calls, instrumentatie. Ze ziet echte waarden (ook ontsleutelde), maar enkel van het pad dat nu toevallig genomen wordt. Voor onbetrouwbare bestanden hoort dat in een afgesloten virtuele machine.

In de praktijk wissel je af: statisch een vermoeden opbouwen, dynamisch toetsen.

### De werkwijze

1. **Triage**: welk bestandsformaat (PE, ELF, Mach-O, APK, ASAR, …)? Welke taal en compiler? Ingepakt?
2. **Oriëntatie**: strings, imports, exports, symbolen. Wat kan dit programma?
3. **Inzoomen**: start bij een aanknopingspunt (een foutmelding, een netwerkoproep) en volg de **cross-references** (wie gebruikt dit?).
4. **Begrijpen**: pseudocode lezen, functies en variabelen een naam geven, hypothesen maken.
5. **Toetsen**: debugger, testinvoer, of een eigen herimplementatie vergelijken met het origineel.
6. **Vastleggen**: wat is waargenomen, wat is afgeleid, wat blijft onbekend?

Stap 6 lijkt administratie, maar is de kern van betrouwbaar werk. REA (deel 8) is er volledig rond gebouwd.

> **Case: GTA Online (februari 2021).** GTA Online laadde jaren ongeveer zes minuten. Een speler (t0st) doorliep de zes stappen zonder broncode. *Triage*: één CPU-kern op 100%, dus het spel rekent. *Oriëntatie*: een sampling profiler, na het uitgepakte spel uit het geheugen te dumpen. *Inzoomen*: twee hete functies in een disassembler en x64dbg. *Begrijpen*: een JSON-bestand van 10 MB (± 63.000 winkelitems); `sscanf` riep bij elk stukje `strlen` op op de hele resterende tekst, en elk item werd lineair met alle vorige vergeleken om dubbels te vinden. Twee keer kwadratisch werk. *Toetsen*: beide functies vervangen met een hook, laadtijd 1 min 50 s (−69%). *Vastleggen*: een blogpost met metingen. Rockstar betaalde $10.000 uit zijn bug bounty "als uitzondering" en bracht in maart 2021 zelf een patch uit.

### Hoe ziet dat eruit?

Ons C-programma, gecompileerd met `-O2` en stripped. Hopper (via REA) geeft voor de naamloze functie `sub_100000460`:

```c
r8 = arg1;
if (arg0[0x2] <= 0x64) {
        r19 = 0x0;
}
else {
        r19 = 0xa;
}
r0 = strcmp(r8, "AP-2026");
r8 = r19 + 0x19;
if (r0 != 0x0) {
        r0 = r19;
}
else {
        r0 = r8;
}
return r0;
```

(Vijf regels met het bewaren van registers zijn weggelaten.) De namen en types zijn weg, maar **de logica staat er volledig**: `0x64` is 100, `0xa` is 10, `0x19` is 25, en de "geheime" code staat er letterlijk.

Let ook op `arg0[0x2]`. Dat is eigenlijk `klant->punten`: acht bytes voorbij het begin van de struct. Hopper kent de struct niet en maakt er een array-index van. Dat soort kleine onwaarheden moet je leren herkennen.

**Kernpunt.** Disassembleren is vertalen, decompileren is reconstrueren. Static analysis toont wat er *kan* gebeuren, dynamic analysis wat er *nu* gebeurt.

---

## Deel 3: De moeilijkheden

*Kernvraag: wat gaat er verloren bij het compileren?*

### Compileren is informatie weggooien

| Verdwijnt | Blijft |
|---|---|
| Commentaar, opmaak | Het gedrag |
| Namen van lokale variabelen | Constanten (100, 10, 25) |
| Types en structs (grotendeels) | Meestal strings |
| Grenzen tussen functies (door inlining) | Oproepen naar het besturingssysteem |
| Abstracties (klassen, generics, loops versus recursie) | Namen van dynamische imports |
| Bestands- en modulestructuur | Toegangspatronen in het geheugen |

Verschillende bronprogramma's kunnen **dezelfde machinecode** opleveren. De omgekeerde weg heeft daarom geen uniek antwoord: een decompiler geeft *een* programma dat past, niet *het* programma dat geschreven werd. Een vergelijking: uit een gebakken taart kan je de ingrediënten bepalen, maar niet de handgeschreven notities in de marge van het recept.

> **Case: matching decompilation (Super Mario 64).** Kan je toch *het* programma terugvinden? In één geval bijna: als je de originele compiler hebt. Bij *matching decompilation* schrijf je C, compileer je die met dezelfde compiler en vlaggen als het origineel (voor de Nintendo 64: IDO van SGI) en vergelijk je byte per byte. Tools: m2c (eerste ruwe C), decomp.me en asm-differ (live verschil), decomp-permuter (probeert automatisch herschrijvingen). De decompilatie van Super Mario 64 (2019) lukte zo goed omdat de Japanse en Amerikaanse versie **niet geoptimaliseerd** gecompileerd waren (`-g`); de Europese versie met `-O2` was veel moeilijker. Let op: de bytes zijn identiek, de namen en het commentaar zijn verzonnen. Toen in mei 2020 een pc-port verscheen, liet Nintendo de verspreide binaries en video's verwijderen; de broncode zelf, die zonder je eigen ROM geen afbeeldingen of geluid heeft, bleef online.

### Zeven concrete moeilijkheden

1. **Code of data?** In een binary staan instructies en gegevens door elkaar. Op x86 zijn instructies bovendien verschillend van lengte: begin je één byte te laat, dan lees je heel andere instructies. Exact bepalen wat code is, is in het algemeen **undecidable**.
2. **Waar begint en eindigt een functie?** Zonder symbolen moet de tool dat raden.
3. **Types en structuren.** Een registerwaarde kan een getal, een adres of een boolean zijn.
4. **Optimalisaties.** Inlining, samengevoegde takken, ontrolde loops, deling vervangen door vermenigvuldiging. In ons C-voorbeeld zijn de twee `if`'s geen branches meer, maar `csel` (*conditional select*).
5. **Indirect jumps.** Functiepointers, vtables en callbacks: naar waar, weet je pas tijdens het draaien.
6. **Bibliotheekcode.** Wat is eigen logica, en wat is gewoon `printf`? Bij static linking verdrinkt het kleine stukje eigen code.
7. **Omvang.** Een echte applicatie telt tienduizenden functies. De moeilijkheid is zelden één functie lezen, wel weten **welke**.

> **Case: static recompilation.** Tussen emulatie (de console nabootsen tijdens het draaien) en decompilatie (leesbare broncode door mensen) zit *static recompilation*: elke instructie wordt vooraf automatisch naar C vertaald (`addiu $r4,$r4,0x20` wordt `ctx->r4 = ADD32(ctx->r4, 0X20);`) en daarna native gecompileerd. Correct, snel, maar onleesbaar. Voorbeelden: *Zelda 64: Recompiled* (Majora's Mask, mei 2024, met N64Recomp) en *Sonic Unleashed Recompiled* (Xbox 360, maart 2025, met XenonRecomp). De README van XenonRecomp toont precies de moeilijkheden van hierboven: function boundaries lezen ze uit de `.pdata`-sectie, jump tables herkennen ze aan het patroon `mtctr` + `bctr`, virtuele calls worden pas tijdens het draaien opgelost, en omdat de Xbox 360 big-endian is, draait elke load en store de bytes om.

### Als de decompiler zich vergist

Een echt voorbeeld uit onze eigen proef. De Rust-versie van `bereken_korting` is 46 instructies lang. Vraag je Hopper om de pseudocode ervan in de stripped release-build, dan krijg je **4.028 regels**.

Waarom? Op het einde roept de functie een error handler aan (`handle_error`) die **nooit terugkeert**. Hopper wist dat niet, nam aan dat de uitvoering gewoon verdergaat, en las `main` en de functies daarna mee als één gigantische functie. De disassembly klopt, de *function boundary* niet.

> **Les.** Pseudocode is een hypothese van een tool. Klopt er iets niet, ga dan terug naar de assembly: die is dichter bij de waarheid.

**Kernpunt.** Compileren gooit namen, types en structuur weg en dat verlies is definitief. Een decompiler vult de gaten op met heuristieken, en die kunnen fout zijn.

---

## Deel 4: Welke talen zijn gemakkelijk, welke moeilijk?

*Kernvraag: waarom is een C#-programma bijna open en een Rust-programma niet?*

### De vuistregel

Niet de *taal* bepaalt hoe moeilijk het is, wel **wat er uiteindelijk geleverd wordt**. Drie vragen volstaan meestal:

1. Wordt er **bytecode** geleverd of **machinecode**?
2. Hoeveel **metadata** (namen, types) moet het platform bewaren om te kunnen werken?
3. Hoeveel heeft de compiler **geoptimaliseerd** en **meegelinkt**?

Dezelfde taal kan dus op twee plaatsen staan: C# als gewone .NET-assembly is heel gemakkelijk, C# met NativeAOT is native code.

### Het overzicht

| Niveau | Wat je krijgt | Voorbeelden | Waarom? |
|---|---|---|---|
| **1. Bijna open** | Leesbare code, vaak met originele namen | Python (`.pyc`), Java (`.class`/`.jar`), Kotlin, C#/.NET (CIL), JavaScript (niet minified) | Bytecode met rijke metadata, of gewoon broncode |
| **2. Leesbaar, namen weg** | Correcte structuur, betekenisloze namen | Minified JavaScript, Electron-apps, Android met R8 | Namen vervangen, structuur en strings blijven |
| **3. Tussenin** | Goede structuur, veel detectivewerk | WebAssembly, Unity IL2CPP, Objective-C, Swift, Go | Machinecode of laag niveau, maar met metadata van de runtime |
| **4. Moeilijk** | Bruikbare pseudocode, namen en types weg | C en C++ (stripped, geoptimaliseerd) | Weinig metadata, wel goed ondersteund door tools |
| **5. Heel moeilijk** | Pseudocode vol ruis | Rust (stripped, release), C++ met veel templates, .NET NativeAOT, Haskell | Inlining, monomorphization, static linking, eigen conventies |
| **6. Extreem** | Enkel een interpreter zichtbaar | Alles wat met virtualization beschermd is (VMProtect, Themida) | De echte logica staat in een onbekende, eigen bytecode |

Deze indeling is een didactische vuistregel, geen meting. Binnen elk niveau zijn er uitzonderingen.

### Niveau 1: waarom bytecode zo open is

Een virtuele machine (JVM, CLR, Python) moet klassen laden, types controleren en reflectie ondersteunen. Daarvoor **moet** ze namen en types in het bestand hebben. Ons voorbeeld in Java, met `javap -p -c`:

```
static int berekenKorting(Korting$Klant, java.lang.String);
   0: iconst_0
   1: istore_2
   2: aload_0
   3: invokevirtual #7     // Method Korting$Klant.punten:()I
   6: bipush        100
   8: if_icmple     14
  11: iinc          2, 10
  14: aload_1
  15: ldc           #13    // String AP-2026
  17: invokevirtual #15    // Method java/lang/String.equals
```

De functienaam, de klasse, het veld `punten`, de types en de string staan er gewoon in. Een decompiler als CFR, Vineflower of JADX hoeft bijna niet te raden. Voor **C#** geldt hetzelfde: in ons bestand `Korting.dll` (6.656 bytes) staan `BerekenKorting` en `AP-2026` letterlijk, ook zonder debugbestand. Tools als ILSpy en dnSpyEx geven bijna de originele C# terug. In **Python**-bytecode staan zelfs de namen van lokale variabelen en de regelnummers.

> **Case: Minecraft.** Minecraft Java Edition werd vanaf het begin met obfuscation geleverd: klassen en methodes heetten `a`, `b`, `c` (niveau 2). De structuur bleef leesbaar, dus de modding-community reconstrueerde de namen zelf (MCP, later Yarn van Fabric), opnieuw bij elke update. In 2019 publiceerde Mojang zelf de *mappings* onder een beperkte licentie, en sinds 26.1-snapshot 1 (december 2025) is het spel helemaal niet meer obfuscated. Obfuscation hield niemand tegen en kostte enkel mod-makers werk. Maar leesbaar is geen open source: de licentie is niet veranderd.

### Niveau 2: JavaScript en Electron

JavaScript wordt als **broncode** geleverd. Een minifier vervangt lokale namen door `a`, `b`, `c`, maar property-namen, strings en structuur blijven meestal staan. Een **Electron**-app (VS Code, Slack, Discord, Notion) is een webapp met een meegeleverde browser; de code zit in een **ASAR**-archief, een eenvoudig archiefformaat zonder bescherming. Werd een **source map** meegeleverd, dan ligt de originele broncode er gewoon naast.

### Niveau 3: native, maar met metadata

- **Go** linkt statisch en is groot, maar de runtime bewaart functienamen voor stack traces (de `pclntab`), ook na `strip`.
- **Objective-C** en **Swift** bewaren klasse-, methode- of typemetadata die de runtime nodig heeft.
- **WebAssembly** heeft getypeerde functies en een gestructureerde control flow, dus geen gokwerk over code en data.
- **Unity IL2CPP** zet C# om naar C++, maar levert een metadatabestand met de originele namen mee.

### Niveau 4 en 5: C tegenover Rust, gemeten

| Build | Bestand | Machinecode (`__text`) | Symbolen | `.rs`-paden | String `AP-2026` |
|---|---|---|---|---|---|
| C, `-O2` | 33.568 | 180 bytes | 6 | 0 | zichtbaar |
| C, stripped | 33.544 | 180 bytes | 4 | 0 | zichtbaar |
| Rust, debug | 500.584 | 227.516 bytes | 963 | 63 | zichtbaar |
| Rust, `opt-level=3` | 489.952 | 221.436 bytes | 881 | 56 | **weg** |
| Rust, stripped | 359.840 | 221.436 bytes | 72 | 56 | **weg** |
| Rust, stripped + LTO + `panic=abort` | 302.560 | 203.536 bytes | 68 | 54 | zichtbaar |

(`rustc` rechtstreeks, zonder Cargo. "Symbolen" is het aantal regels van `nm`, inclusief imports; ".rs-paden" het aantal regels van `strings` met `.rs`.)

Drie lessen:

1. **Verdrinken.** 180 bytes machinecode tegenover ruim 221.000: meer dan **1.200 keer** zoveel, voor dezelfde logica. Hopper vindt 5 procedures in de stripped C-versie (waarvan 3 verwijzingen naar libc) en 711 in de stripped Rust-versie. Microsoft zag hetzelfde bij een kleine downloader: minder dan 100 functies en minder dan 20 KB in C++, bijna 10.000 functies en meer dan 3 MB in Rust (RIFT, juni 2025). In beide gevallen linkt C(++) dynamisch en Rust statisch: een deel van het verschil komt dus van die keuze, niet van de taal zelf.
2. **Strings kunnen verdwijnen.** Rust weet dat `code` precies 7 bytes lang moet zijn en vervangt de vergelijking door twee getallen van 4 bytes die elkaar overlappen: `0x322d5041` is "AP-2" en `0x36323032` is "2026" (little-endian). `strings` en REA's `search_strings` vinden niets. Wie de pseudocode leest, vindt het wel: `*(int32_t *)r2 ^ 0x322d5041 | *(int32_t *)(r2 + 0x3) ^ 0x36323032`. **Een lege zoekopdracht is dus geen bewijs van afwezigheid.**
3. **Meer instellingen is niet automatisch veiliger.** De "strengste" build (LTO, één codegen unit, abort) toont de string *weer wel*. Een optimalisatie is geen beveiliging: ze heeft toevallige gevolgen.

### Waarom Rust zo moeilijk is

- **Static linking**: de standaardbibliotheek en alle crates zitten erin.
- **Monomorphization**: `Vec<u8>`, `Vec<String>` en `Vec<Klant>` hebben elk eigen functies.
- **Inlining** van iterators en closures wist function boundaries uit.
- **Geen C-conventies**: de Rust-ABI is niet stabiel. In ons voorbeeld is `klant: &Klant` zelfs verdwenen als parameter: de compiler gaf enkel het getal `punten` door in een register.
- **Strings zonder eindnul**: een `&str` is een (adres, lengte)-paar. Een C-tool die op een nulbyte wacht, plakt strings aan elkaar.
- **Enums**: de discriminant en niches zijn keuzes van de compiler. In ons voorbeeld betekent `-1` in het eerste veld "Ok".
- **Panic- en drop-paden**: extra code die niemand geschreven heeft.

### Wat Rust wél verraadt

- **Symbolen** zolang er niet stripped is. De huidige *v0 mangling* is leesbaar: `_RNvCs…7korting15bereken_korting` bevat crate- en functienaam. De compiler schakelde op 21 november 2025 in nightly over op v0; onze stabiele 1.99.1-build gebruikt het ook.
- **De exports trie** (macOS): `nm` toont na het strippen geen enkele Rust-functie meer, maar een aparte, gecomprimeerde exporttabel bevat nog ongeveer 280 namen uit de standaardbibliotheek. Hopper leest die wel, en geeft die functies dus toch een naam. Onze eigen functie `bereken_korting` staat er niet bij. Les: *stripped* betekent niet dat **alle** namen weg zijn, en één tool zegt niet alles.
- **Panic-paden**: zelfs stripped 56 keer een pad, zoals `/rustc/58cf8f9c…/library/core/src/cell/once.rs`. Daaruit lees je de exacte compilercommit. Bij gewone crates staan vaak ook de cratenaam en versie in het pad, en soms de gebruikersnaam van de ontwikkelaar.
- **Vergelijkbaarheid**: ken je compiler en crates, dan kan je ze zelf bouwen, en de bibliotheekfuncties herkennen en wegstrepen. Dat is wat **RIFT** van Microsoft doet (FLIRT-signatures en binary diffing).

### Wat zegt onderzoek?

- *Decompiling Rust* (Zhou, Univ. of Toronto, juli 2025): vijf kleine programma's, Ghidra 10.3.3. Generieke types, trait-methodes en error handling doen de kwaliteit sterk dalen, vooral in release-builds. **Beperking**: kleine steekproef, één (oude) decompiler, deels subjectieve scores, en het is een preprint met onafgewerkte passages.
- *SoK: Are LLMs Reliable at Source Code Recovery?* (oktober 2026): 45.000 teststalen. Voor niet-C-talen compileert de door een LLM teruggewonnen code vaak opnieuw (Rust 68%, C++ 94%), maar de code die ook **correct werkt** zakt naar 1 tot 13%, tegenover 47% voor C. **Compileren is niet hetzelfde als kloppen.** Een groot deel van de gevallen faalt al omdat de function signature niet klopt.
- De tools halen in: **IDA 9.5** (26 oktober 2026) herkent Rust-binaries zonder debuginfo, breidt de ondersteuning voor de Rust-ABI uit naar onder andere ARM64, en verwerkt Rust-types.

**Kernpunt.** Hoe meer metadata het platform nodig heeft, hoe gemakkelijker. Bytecode is bijna open; stripped Rust is moeilijk door omvang, inlining en ontbrekende types. Moeilijk betekent niet onmogelijk: in ons voorbeeld stond de volledige logica er nog.

---

## Deel 5: Wat kan je ertegen doen?

*Kernvraag: welke verdediging helpt waartegen?*

### Eerst: tegen wie?

Een verdediging zonder threat model is weggegooid geld. Wil je een toevallige nieuwsgierige tegenhouden, een concurrent vertragen, of een gemotiveerd team? Het realistische doel is **kosten verhogen en tijd winnen**, niet onmogelijk maken.

> **Case: twaalf weken Denuvo.** Denuvo beschermt pc-games met VM-obfuscation en licentiecontroles en wordt toch gekraakt. W. Volckmann (*Entertainment Computing*, 2025) schatte voor 86 Steam-games de omzet via reviews en spelersaantallen. Wordt Denuvo meteen gekraakt, dan verliest een game ongeveer 20% van zijn totale omzet; houdt het twaalf weken stand, dan is het verlies bijna nul. Zijn conclusie: weinig reden om Denuvo langer dan drie maanden te gebruiken. Uitgevers doen dat ook: *007 First Light* verwijderde Denuvo 58 dagen na de release (juli 2026), het uitvoerbare bestand werd 263 MB kleiner. De prijs voor eerlijke spelers: *Resident Evil Village* haperde in 2021, de gekraakte versie niet. Tegengeluid: een studie voor de Europese Commissie (Ecorys, 2017) vond geen robuust bewijs dat piraterij gameverkoop verdringt. Het principe blijft: bescherming koopt tijd, en die tijd heeft een prijs.

### De technieken

| Techniek | Wat het doet | Kost jou | Helpt tegen |
|---|---|---|---|
| **Strippen** | Symbolen en debuginfo verwijderen | Bijna niets (bewaar ze apart voor crashrapporten) | Meelezen met namen |
| **Minification / hernoemen** (R8, terser) | Namen vervangen | Weinig | Snel begrip |
| **Optimalisatie / LTO** | Grenzen vervagen | Langere builds | Nevenwerking, geen beveiliging |
| **Native compileren** (NativeAOT, GraalVM) | Bytecode en metadata weg | Grotere builds, beperkte reflectie | Bytecode-decompilers |
| **String encryption** | Strings pas ontsleutelen bij gebruik | Wat snelheid | `strings`; niet tegen een debugger |
| **Control-flow flattening** | Alle blokken in één grote `switch` | Trager, groter | Pseudocode lezen |
| **Opaque predicates** | Voorwaarden met vaste uitkomst die moeilijk te bewijzen is | Weinig | Automatische analyse |
| **Instruction substitution / MBA** | `a + b` wordt een lange formule | Trager | Patroonherkenning |
| **Packing** | Code gecomprimeerd of versleuteld, uitpakken bij start | Antivirus slaat aan | Static analysis |
| **Anti-debug, anti-VM** | Detecteren dat iemand meekijkt | Fragiel, stoort echte gebruikers | Dynamic analysis |
| **Integrity check** | Aanpassingen aan de code opmerken | Complexiteit | Patchen |
| **Virtualization** | Code omzetten naar een eigen, willekeurige bytecode | Zeer traag, zeer groot | Bijna alles, tijdelijk |
| **Logica naar de server** | De code wordt nooit geleverd | Server, netwerk, latency | **Alles, voor dat stuk** |
| **Hardware** (secure enclave, TPM) | Sleutels verlaten de chip niet | Platformafhankelijk | Sleutels stelen |

### Control-flow flattening in het klein

```js
// origineel
function origineel(punten, ok) {
  let korting = 0;
  if (punten > 100) korting += 10;
  if (ok) korting += 25;
  return korting;
}

// afgevlakt
function afgevlakt(punten, ok) {
  let s = 3, korting = 0;
  while (s !== 0) switch (s) {
    case 3: s = punten > 100 ? 7 : 5; break;
    case 7: korting += 10; s = 5; break;
    case 5: s = ok ? 1 : 0; break;
    case 1: korting += 25; s = 0; break;
  }
  return korting;
}

console.log(origineel(150, true), afgevlakt(150, true)); // 35 35
```

Het gedrag is identiek, maar de structuur ("eerst dit, dan dat") zit nu verstopt in de state `s`.

### Wat je in de praktijk doet

1. **Geen geheimen in de client.** Geen API-sleutels, geen wachtwoorden, geen "verborgen" kortingscode.
2. **Beslis op de server.** De client toont, de server beslist: prijzen, rechten, licenties.
3. **Strip release-builds** en lever geen source maps of debuginfo mee. Bij Rust: `strip = "symbols"` en paden wegwerken met `--remap-path-prefix`.
4. **Maak het herroepbaar.** Korte tokens, sleutels per gebruiker, updates.
5. **Pas dan obfuscation**, enkel op het kleine deel dat het waard is, en meet de kost.
6. **Juridische bescherming**: licentie, auteursrecht, bedrijfsgeheim.

De kortingscode uit ons voorbeeld hoort dus niet *beter verstopt* te worden, ze hoort **niet in de client**.

> **Case: games die de client vertrouwden.** In *The Division* (2016) meldde de client zelf positie en gezondheid; cheaters teleporteerden en werden onsterfelijk. *bnetd*, een nagebouwde Battle.net-server, antwoordde altijd "okay" op elke CD-key, en de game geloofde het. *Valorant* (2020) doet het omgekeerde: de server stuurt pas de positie van een vijand als je hem bijna kan zien (*fog of war*), zodat een wallhack niets te lezen heeft; dat kostte eerst de helft van de serverrekentijd, na optimalisatie minder dan 2%. Kan je de client niet controleren, dan sluit je platformen uit: Apex Legends blokkeerde in 2024 Linux en de Steam Deck. **Regel:** wat de client weet, weet de cheater; wat de client beslist, beslist de cheater.

### Een Rust-profiel voor releases

```toml
[profile.release]
strip = "symbols"
lto = "fat"
codegen-units = 1
panic = "abort"
```

Dat maakt de binary kleiner en verwijdert namen. Het is geen beveiliging: zie rij 6 van de meting in deel 4. En `panic = "abort"` verandert het gedrag (geen `catch_unwind`, destructors lopen niet bij een panic).

**Kernpunt.** Strippen en minificeren zijn goedkope hygiëne, obfuscation koopt tijd. Enkel code die je **niet levert**, kan niet gelezen worden.

---

## Deel 6: Waarom is het zo moeilijk tegen te gaan?

*Kernvraag: waarom wint de aanvaller uiteindelijk?*

### Het fundamentele probleem

**De processor moet de code kunnen uitvoeren.** Op een toestel dat de aanvaller bezit, moet elke instructie op een bepaald moment in leesbare vorm bij de processor aankomen. Wat de processor kan lezen, kan de eigenaar van de processor ook lezen. Dit heet een **white-box** of *man-at-the-end*-situatie: je verdedigt een slot waarvan de inbreker het slot, de sleutel en de werkplaats bezit.

### De asymmetrie

| Verdediger | Aanvaller |
|---|---|
| Moet **alles** beschermen | Heeft **één** gat nodig |
| Moet het vóór de release goed doen | Heeft daarna onbeperkt tijd |
| Mag de gebruiker niet storen | Mag traag en omslachtig werken |
| Betaalt de kost bij **elke** uitvoering | Betaalt **één keer**, en deelt het resultaat |
| Moet alles laten werken | Moet enkel begrijpen wat interessant is |

> **Case: de strijd om de laagste laag.** In games zie je de man-at-the-end als een wapenwedloop over wie het laagst in het systeem zit. Denuvo draait in het spel (ring 3). Anti-cheat zoals Riot Vanguard draait in de kernel (ring 0) en startte mee met Windows, omdat een cheat anders een kwetsbare maar ondertekende driver kan laden en weer verdwijnen. Sinds eind 2025 omzeilen crackers Denuvo met een eigen hypervisor (ring −1) die de controles van Denuvo onderschept; de prijs is dat de gebruiker de beveiliging van Windows (VBS, HVCI) uitschakelt. Denuvo daagde in september 2026 de cracker voices38 voor de rechter. Onder alles zit de hardware: een DMA-kaart leest het geheugen rechtstreeks en de cheat draait op een tweede pc. De verdediging verhuist daarom naar *attestation*: *Vanguard On-Demand* (juni 2026) laat de TPM bijhouden welke drivers sinds het opstarten laadden en vraagt daar achteraf bewijs van. Na de CrowdStrike-crash (juli 2024, 8,5 miljoen pc's) laat Microsoft antivirus sinds november 2026 buiten de kernel draaien.

### Het theoretische antwoord

Kan perfecte obfuscation bestaan? **Barak e.a. (2001)** bewezen dat het in het algemeen onmogelijk is. Hun ideaal heet **virtual black-box**: wat je kan leren uit de verborgen code, zou je ook moeten kunnen leren door het programma enkel als zwarte doos te gebruiken. Ze construeren functies waarvoor geen enkele obfuscator dat kan. Let op wat dit **niet** zegt: niet dat elk programma gemakkelijk te ontcijferen is, wel dat er **geen algemene methode** bestaat die alles perfect verbergt.

Een zwakkere vorm, **indistinguishability obfuscation** (iO), kan wel: Jain, Lin en Sahai toonden in 2020 aan dat ze bestaat op basis van vier gangbare cryptografische aannames. iO garandeert enkel dat je twee even grote programma's met hetzelfde gedrag na obfuscation niet kan onderscheiden. Het is een theoretische doorbraak en voor gewone software niet bruikbaar: veel te traag.

### Verborgen code heeft een prijs

Virtualization is de sterkste gangbare techniek. Pushan (maart 2026) geeft een idee van de kost: voorbeelden van samen 1.125 instructies groeiden naar ongeveer 531.790 onder VMProtect en naar ruim 5 miljoen onder Themida. En toch reconstrueert Pushan bij 17 van 28 met VMProtect of Themida beschermde binaries de control flow **volledig**. Van de 1.000 met Tigress beschermde binaries kon het er 988 volledig analyseren.

> **Case: consoles.** Zelfs wie de hele hardware ontwerpt, verliest. De PS3 ondertekende software met ECDSA, maar Sony gebruikte telkens hetzelfde "willekeurige" getal; met twee handtekeningen kon fail0verflow (2010) de private key uitrekenen. De Switch (2018) had een fout in de bootROM van de Tegra X1: een USB-verzoek kopieerde tot 65.535 bytes in een kleine buffer zonder controle. ROM kan je niet updaten, dus enkel nieuwe hardware loste het op. De eerste Switch 2-jailbreak (oktober 2026) liep via een oud Switch 1-spel en werd volgens Nintendo Life gebouwd met hulp van OpenAI Codex. Kerckhoffs in de praktijk: de cryptografie was in orde, de implementatie niet.

### Verdediging die zich tegen jou keert

- Packers en anti-debugtrucs worden ook door malware gebruikt: **antivirus** slaat aan.
- Crashrapporten worden onleesbaar, prestaties dalen, toegankelijkheidstools werken soms niet meer.
- Obfuscation kan **echte kwetsbaarheden verbergen** voor de mensen die ze willen melden.
- *Security through obscurity*: Kerckhoffs zei in 1883 al dat een systeem veilig moet blijven als alles behalve de sleutel bekend is.

### En nu wordt de aanvaller goedkoper

De klassieke redenering was economisch: maak het duur genoeg en niemand doet het. AI-agents verlagen precies die kost (deel 9). *Cheap Reverse Engineering and What It Will Do* (oktober 2026) stelt dat ook het **recht** daarop steunt: veel regels laten reverse engineering toe omdat het toch moeilijk en duur is. Valt die drempel weg, dan komen die regels onder druk.

**Kernpunt.** Je levert de code aan de tegenstander en zijn processor moet ze kunnen lezen. Bescherming is daarom een kwestie van kosten en tijd, nooit van onmogelijkheid.

---

## Praktijk: GTA VI, een console-exclusive op pc?

*Kernvraag: wat gebeurt er als een console eigenlijk een pc is?*

*Grand Theft Auto VI* verscheen op 19 november 2026, enkel voor PlayStation 5 en Xbox Series. Volgens Take-Two bracht de game op de eerste dag 3,79 miljard dollar op. Een pc-versie is niet aangekondigd. Binnen twee weken lekte een Xbox-versie, verschenen er tientallen projecten om ze op pc te laten draaien, en haalde Take-Two bijna 14.000 repositories van GitHub. Het verhaal raakt bijna elk begrip uit deze les. Veel beweringen erin zijn door niemand onafhankelijk gecontroleerd; daarom staat telkens wie iets beweert.

### Twee weken in november

| Datum | Wat gebeurde er? |
|---|---|
| 19/11 | Release. Een lekker die zich "Cyberleek" noemt, zet een Xbox-build van 209 GB (versie 1.0.2.1) op torrents, zonder het hoofdprogramma (Take-Two spreekt zelf van 20 november). |
| 21/11 | *Leonida* verschijnt op GitHub, gestart door een scholier die zegt 15 te zijn. De Discord-server groeit tot bijna 180.000 leden. |
| 23/11 | Het hoofdprogramma lekt alsnog, `game_scarlett_master.exe` (Scarlett is de codenaam van de Xbox Series), met een manifest over "anti-consumerism in the games industry". |
| 24/11 | Eerste DMCA-verzoek: Leonida en 3.007 repositories. De Discord-server verdwijnt; de projectleider schrijft "I quit guys. I'm sorry", een dag later "Leonida is NOT dead". |
| 01/12 | Elf verzoeken, samen ongeveer 7.860 repositories, vooral rond *VIctory* (2.700) en *VIctory-NVIDIA* (3.400). |
| 03/12 | Tien verzoeken, ongeveer 3.030 repositories, waaronder de compatibiliteitslaag *XCL* en *Mandy*, de opvolger van Leonida. |

Samen 22 verzoeken en ongeveer 13.900 repositories, vooral forks: GitHub schakelt een volledig forknetwerk uit als het oorspronkelijke project nog actief geforkt wordt. Op 5 december was er geen enkele tegenvordering.

### Dezelfde processor, en toch geen pc

De PlayStation 3 (Cell) en de Xbox 360 (Xenon) hadden PowerPC-processoren, big-endian. Elke instructie moet je vertalen: tijdens het draaien met een emulator, of vooraf zoals XenonRecomp. De Xbox Series heeft een AMD Zen 2-processor, x86-64 zoals je pc, en het programma is een gewoon PE-bestand. De CPU-code moet dus **niet** vertaald worden. Het werk verschuift naar vier plaatsen:

1. de **systeemfuncties** van de Xbox nabootsen (*high-level emulation*), zoals Wine dat voor Windows doet;
2. de **GPU-code** vertalen: 26.503 voorgecompileerde shaders;
3. het **geheugenmodel** overbruggen: op de console delen CPU en GPU het geheugen, op een pc niet;
4. **kleine ISA-verschillen**: de game gebruikt de AMD-instructies `insertq` en `extrq` (SSE4a), die Intel-processoren en Rosetta niet hebben. Dezelfde instructieset is dus niet dezelfde machine.

Leonida noemde zich een "Native PC Recompilation", maar de CPU-code draait zoals ze is: het is eerder een Wine voor de Xbox. Dezelfde maker schreef eerder wel een echte static recompiler (*Hookshot*, ARM64 naar C). Woorden in een README zijn claims.

### Een Xbox-programma laden op Windows

Het best gedocumenteerde project, *blackbebec*, lost elke import van de game op in vier stappen: (1) een eigen nagebouwde functie, (2) een echte Windows-DLL waar dat mag, (3) een DLL die bij de game zit, (4) anders een **stub** die bij aanroep de naam van de ontbrekende functie meldt. Die stub maakt er black-box onderzoek van: je hoeft niet vooraf te weten welke van de duizenden Xbox-functies de game nodig heeft; de game vertelt het je. Verder: exceptions via de `.pdata`-sectie (dezelfde tabel als bij XenonRecomp), het eigen geheugenbeheer (XMem), bestanden, de controller en `xgameruntime.dll`. Online diensten antwoorden "als een offline console", en de Xbox-variant van Direct3D (D3D12.X) wordt vertaald naar gewone D3D12 of Vulkan. Het is de methode van Wine en van de Photoshop-installer onder Linux.

### Het echte werk: shaders en geheugen

Een console heeft altijd dezelfde grafische chip, dus worden shaders vooraf gecompileerd naar machinecode van die chip (AMD RDNA2). Een pc-driver aanvaardt geen ruwe machinecode, ook niet op een AMD-kaart ("the Windows driver takes no raw code, the two generations differ"). Elke shader moet dus gedisassembleerd worden, via een eigen tussentaal (SSA) vertaald naar DXIL (Direct3D) of SPIR-V (Vulkan), en daarna door de driver opnieuw gecompileerd. Bovendien rekenen 21.545 shaders met 64 lanes tegelijk, NVIDIA-kaarten met 32.

Het grootste prestatieprobleem is het geheugen: alles wat de CPU schrijft en de GPU leest (of omgekeerd) moet opgemerkt en gekopieerd worden. In blackbebec daalde de tijd per beeld van 280 ms naar 46–65 ms, bij 40–46 GB werkgeheugen. De fouten zijn leerrijk: boten zonken omdat de door de GPU berekende hoogtekaart van de zee nooit naar de CPU teruggekopieerd werd, en reflecties waren wazig omdat `Log` in DXIL in basis 2 rekent. En Leonida meldde dat alle 26.503 vertaalde shaders de validator passeerden. Een validator controleert de vorm, niet het resultaat: **geldig is niet juist**.

### Hoe ver kwamen ze?

| Project | Bewering | Wie zegt het? |
|---|---|---|
| Leonida | Openingsbeelden en eerste instellingen, dan een zwart scherm | Beelden van het project |
| VIctory | "Run Grand Theft Auto VI from first boot into the world" | Commitbericht |
| VIctory-NVIDIA | 26–30 fps op een RTX 5070, met DLSS-framegeneratie | De maker |
| blackbebec | 6–14 fps in de open wereld (RTX 4070, 4/12) | De maker |
| VIa (macOS) | ± 2 fps op een M4 Pro, 16 uur om de shaders te vertalen | De maker |
| Xbox2Windows | 851 van 12.101 pixel shaders geverifieerd; "Full-game startup is unverified" | De maker |

Niets daarvan is onafhankelijk nagemeten. De opvolger van Leonida schrijft dat de repository "developed by automated workers under a lead" is; een analyse die de Daily Caller aanhaalt, telde 9.404 pull requests in 71 uur met Claude Code als meest vermelde tool (niet gecontroleerd). En de hype trok fraude aan: een virale "port"-video bleek GTA V-beelden, Bitdefender vond nep-repositories met de ClickFix-truc, en de *TrojanPony*-campagne maakte 487 repositories, waaronder 51 nepports, met een programma dat wachtwoorden steelt.

### Take-Two slaat terug

Volgens Take-Two zouden de projecten "decompile, translate, and recompile these leaked console binaries into an unauthorized, functioning PC build of Grand Theft Auto VI prior to Take-Two's commercial release". Dat laatste is opvallend, want officieel is er geen pc-versie aangekondigd. Het argument "breng je eigen bestanden mee" noemt Take-Two "intentionally misleading". GitHub schreef bij bijna elk verzoek dat het onvoldoende informatie vond voor een geldige claim over het omzeilen van beveiliging (§ 1201 DMCA), maar wel "other valid copyright claim(s)": in de repositories zat dus geen kraaktool. Het bewijs in de verzoeken was nooit gamecode, wel READMEs, commitberichten, screenshots en creditbestanden. Opvallend detail: het X-account van GitHub promootte AnyPS5, een vergelijkbaar project voor PS5-games die je zelf bezit, en wiste die post snel.

> **Kernpunt.** Bescherming: de versleuteling van de Xbox werd niet gekraakt, het lek kwam eromheen. Techniek: bij dezelfde ISA is de CPU het makkelijke deel; het werk zit in API's, GPU-code en geheugen. Recht: art. 5(3) en 6 van de Softwarerichtlijn en de interoperabiliteitsuitzondering van de DMCA (§ 1201(f)) vragen een rechtmatig verkregen exemplaar; een gelekte build valt erbuiten, terwijl projecten als Zelda 64: Recompiled en AnyPS5 met je eigen game werken en online blijven. Verificatie: claims zijn zelf gerapporteerd, en waar hype is, is malware.

---

## Deel 7: De klassieke tooling

*Kernvraag: welk gereedschap voor welk bestand?*

### Triage

| Tool | Waarvoor |
|---|---|
| `file` | Bestandsformaat en architectuur |
| `strings` | Leesbare tekst |
| `nm`, `objdump`, `otool`, `readelf` | Symbolen, secties, disassembly |
| Detect It Easy | Compiler, packer en protector herkennen |
| YARA | Zoeken met patroonregels |
| binwalk, unblob | Firmware en ingebedde bestanden uitpakken |

### De grote decompilers voor machinecode

| Tool | Licentie | Sterk in | Kanttekening |
|---|---|---|---|
| **Ghidra** (NSA, 2019) | Open source | Veel architecturen, scripts, headless, samenwerken | Java-app; 12.2 (okt. 2026) vereist JDK 25 |
| **IDA Pro + Hex-Rays** | Commercieel | De klassieke reference; FLIRT-signatures; Rust in 9.5 | Duur |
| **Binary Ninja** | Commercieel | Goede API en meerdere IR-lagen | |
| **Hopper** | Commercieel, demo | macOS en Linux; Objective-C | Gebruikten wij in deze les |
| **radare2 / Rizin + Cutter** | Open source | Commandoregel, scripting | Steile leercurve |
| **angr** | Open source | Symbolische uitvoering, in Python | Onderzoek, schaalt beperkt |
| **Kuna** | Open source (Apache 2.0) | Eén uitvoerbaar bestand, gemakkelijk te automatiseren | Nieuw |

### Voor bytecode en scripttalen

| Platform | Tools |
|---|---|
| .NET | **ILSpy**, **dnSpyEx** (met debugger) |
| Java | **CFR**, **Vineflower**, Procyon |
| Android | **JADX** (code), **Apktool** (resources) , JEB (commercieel) |
| Python | `dis` (ingebouwd), **pycdc** |
| JavaScript | Prettier, **wakaru**, webcrack, source maps, `asar` |
| WebAssembly | **WABT** (`wasm2wat`, `wasm-decompile`), Ghidra-plugin |
| Unity | Il2CppDumper, AssetRipper |

### Dynamisch

| Tool | Waarvoor |
|---|---|
| **GDB**, **LLDB**, x64dbg, WinDbg | Debuggen |
| **Frida** | Functies onderscheppen in een draaiend proces, met JavaScript |
| `strace`, `dtruss`, Procmon | System calls volgen |
| **Wireshark**, **mitmproxy** | Netwerkverkeer |
| Chrome DevTools | Webapps en Electron |
| BinDiff, Diaphora | Twee versies van een binary vergelijken |

### Hoe werkt een decompiler vanbinnen?

1. **Laden**: het formaat (PE/ELF/Mach-O) ontleden.
2. **Disassembleren**: bytes worden instructies.
3. **Liften**: instructies naar een eigen IR, bij Ghidra *P-Code*. Zo moet de rest maar één keer geschreven worden voor alle processoren.
4. **Control-flow graph**: basic blocks en jumps.
5. **Dataflow**: registers worden variabelen (SSA-vorm), dode code verdwijnt.
6. **Type-inferentie**: wat is een adres, een getal, een struct?
7. **Structureren**: van `goto`'s naar `if`, `while`, `switch`.
8. **Uitvoer** als pseudocode.

Het is een compiler in omgekeerde richting. Je herkent de IR uit de les over WebAssembly: dezelfde reden, andere richting.

**Kernpunt.** Eerst triage, dan pas een decompiler kiezen: een .NET-bestand in Ghidra openen is het verkeerde gereedschap, een Rust-binary in ILSpy ook.

---

## Praktijk: Adobe-software die blijft leven

*Kernvraag: hoe herbouw je een programma dat zijn maker heeft opgegeven?*

Volgens de Video Game History Foundation (2023) is 87% van de klassieke games die in de VS verschenen niet meer te koop. Het Europese burgerinitiatief *Stop Destroying Videogames* haalde bijna 1,3 miljoen geldige handtekeningen; de Europese Commissie antwoordde in juni 2026 dat ze geen wettelijke plicht kan opleggen om games speelbaar te houden. Als de wet het niet regelt, blijft reverse engineering de enige weg. Adobe-software toont hoe dat gaat.

### Flash en Ruffle

Flash was jarenlang het grootste beveiligingsprobleem van het web: in het lek van Hacking Team (2015) zaten drie onbekende Flash-lekken, alle drie *use-after-free*. Adobe stopte op 31 december 2020, en op 12 januari 2021 blokkeerde Flash Player zichzelf. **Ruffle** is Flash Player opnieuw geschreven in **Rust** en gecompileerd naar **WebAssembly**. Het Internet Archive, Newgrounds, Armor Games en Coolmath Games gebruiken het; sinds mei 2026 bestaan er stabiele versies, en in november 2026 zette itch.io 2.581 Flash-games weer online met Ruffle. Van de API van ActionScript 3 was begin 2023 een kwart nagebouwd, in november 2026 82%.

**De methode.** Elke test is een klein Flash-programma (`test.swf`) dat met `trace()` uitvoer schrijft, plus de uitvoer van de echte Flash Player (`output.txt`). Ruffle moet exact hetzelfde geven; er zijn er meer dan 4.500. Zo vind je ook de rare kantjes, zoals een `URLRequest` met een lege body die als GET vertrekt. De handleiding voor bijdragers verbiedt uitdrukkelijk om Flash Player of Adobe Animate te decompileren: enkel de uitvoer bekijken. Dat is black-box reverse engineering, en het past in artikel 5(3) van de Softwarerichtlijn (observeren en testen mag, een contract kan het niet verbieden). De keerzijde: een project met meer dan een miljoen gebruikers kreeg in totaal ongeveer $179.000 aan giften, en de makers schrijven over burn-out.

### Shockwave en Lingo

Macromedia Director en de Shockwave-speler (gestopt in 2019) draaiden veel cd-roms en webgames, zoals Habbo Hotel. **ProjectorRays** maakt van een beschermde film (`.dcr`) weer een bewerkbare (`.dir`) en zet daarbij de Lingo-bytecode terug om in broncode: voor veel oude projecten de enige kopie die nog bestaat. **dirplayer-rs** (maart 2026) is een volledige Director-speler in Rust en WebAssembly; Habbo Hotel en LEGO Junkbot zijn speelbaar. ScummVM herkent bijna 1.600 Director-titels. De lange staart: elke native plug-in (Xtra) moet je apart reverse engineeren en nabouwen. Lingo is bytecode met namen en structuur (niveau 1), daarom lukt decompileren hier tot leesbare code.

### Photoshop op Linux

De installer van Creative Cloud is een HTML/JavaScript-app die draait in MSHTML (de Internet Explorer-engine van Windows) en MSXML. Wine bouwt die na, met kleine verschillen. In januari 2026 stuurde een ontwikkelaar (*PhialsBasement*) patches in: event-handlers in IE9-modus werden als tekst bewaard in plaats van uitgevoerd, en Windows aanvaardt een XML-declaratie midden in een element, wat libxml2 terecht weigert. Je moet dus nabouwen wat het origineel werkelijk doet, inclusief zijn fouten. Wine verbiedt al dertig jaar om Windows-code te disassembleren of gelekte broncode te bekijken; bijdragers schrijven testprogramma's die het gedrag op echt Windows meten. Een reviewer vroeg tests die op Windows slagen ("if tests pass on Windows reliably, it means the behavior is correct"); in februari 2026 werd een deel opgenomen, de rest zit in aparte builds.

### Formaten: PSD, XD en Animate

Adobe publiceert een specificatie van PSD, maar met passages als "not documented"; volgens de documentatie van Krita moet je PSD reverse engineeren. **Photopea**, sinds 2013 het werk van één ontwikkelaar, opent PSD, XD, Sketch en Figma in de browser. Adobe XD wordt sinds 2023 niet meer ontwikkeld. Een `.xd`-bestand is een ZIP met JSON; met `unzip -Zv` vergeleek iemand een werkend en een kapot bestand en vond zo de oorzaak van "error 86": het bestand `mimetype` moet als eerste en ongecomprimeerd in het archief staan. Op 2 februari 2026 kondigde Adobe het einde van Animate aan, twee dagen later draaide het dat terug na protest. **Kernpunt:** een gesloten formaat is een afhankelijkheid; het formaat reverse engineeren is vaak de enige uitweg, en het doel daarvan heet interoperabiliteit.

## Deel 8: Trend: REA, reverse engineer anything

*Kernvraag: wat doet REA eigenlijk allemaal?*

### Wat is het?

**REA** (*Reverse Engineer Anything*, `morluto/rea`) is een open-sourceproject (MIT, TypeScript) dat reverse-engineeringtools beschikbaar maakt voor **AI-agents**. De repository bestaat sinds 14 april 2026; versie 7.0.0 verscheen op 30 november 2026. Op die dag toonde de GitHub-API ongeveer 484.000 sterren. Dat is een maat voor aandacht, niet voor kwaliteit.

Er zijn twee onderdelen die je uit elkaar moet houden:

- De **skill** `reverse-engineer-anything`: een map Markdown met **instructies** voor de agent. Welke tool voor welk bestand? Hoe bewijs je een conclusie? Een skill voert zelf niets uit. Wie enkel de skill installeert, heeft dus nog geen tools.
- De **MCP-server en CLI** `rea-agents` (npm): de **tools** zelf. Via het Model Context Protocol roept een agent ze aan. De CLI biedt dezelfde workflows in de terminal.

> **MCP** (Model Context Protocol) is een standaard waarmee een AI-agent externe tools kan ontdekken en aanroepen. Zie ook de les over GraphQL.

### REA decompileert niet zelf

Dit is het belangrijkste misverstand. REA is een **orchestration layer**: voor native decompilatie roept het een bestaande engine aan. REA noemt dat een **provider**.

```
Jij → AI-agent (Claude Code, Codex, Cursor, …)
        │  skill: instructies (Markdown)
        │  MCP: toolaanroepen (JSON)
        ▼
      REA-server (lokaal, Node.js)
        ├─ eigen parsers ............ PE/ELF/Mach-O-headers, .NET-metadata, JavaScript, ASAR, plist, …
        ├─ decompiler-providers ..... Hopper · Ghidra · IDA · Kuna
        ├─ gespecialiseerde tools ... JADX, Apktool, WABT, Binwalk/Unblob, pwntools, YARA, …
        └─ runtime .................. browser via CDP, Electron, LLDB, GDB, Frida, procescaptures
        ▼
      Evidence (JSON met herkomst, zekerheid en beperkingen) → terug naar de agent
```

### Welke tools gebruikt REA?

| Doelwit | Tool achter REA | Meegeleverd? |
|---|---|---|
| Native binary | **Hopper**, **Ghidra**, **IDA** (via MCP) of **Kuna** | Nee; `setup` kan Hopper installeren na toestemming |
| .NET (metadata, CIL) | Eigen statische parser | Ja |
| JavaScript, ASAR, Electron | Eigen analyse (Babel-parser, source maps; wakaru voor reconstructie) | Ja |
| Android-code | **JADX** (headless MCP) en een JDK | Nee |
| Android-resources | **Apktool** | Nee |
| Firmware | **Binwalk**, **Unblob** | Nee |
| WebAssembly | **WABT** | Nee |
| ELF-layout en crashdumps | **pwntools**, optioneel **GDB/pwndbg** | Nee |
| EVM (smart contracts) | **evmole** | Ja |
| Web en Electron (draaiend) | **Chrome DevTools Protocol** (playwright-core) | Browser zelf nodig |
| Native oproepen observeren | **LLDB** (macOS), **GDB** (Linux), **Frida** | Nee |
| Extra disassembly | **objdump**, **Rizin/Cutter** | Nee |
| Patroonregels | **YARA** | Nee |
| Netwerkcaptures | HAR (ingebouwd), **mitmproxy** (`mitmdump`) | Deels |
| Go, Rust, Godot, Unity IL2CPP, ROM's, SQLite, … | Eigen parsers van headers en metadata | Ja |

Die laatste rij verdient nuance: `inspect_rust_binary` **decompileert geen Rust**. Het leest de afhankelijkheden die `cargo-auditable` in een binary bewaarde, en zoekt een compilercommit in de paden. Zonder `cargo-auditable` is de lijst onbekend (en dat zegt het eerlijk). Rust-code lezen gebeurt nog altijd via Hopper, Ghidra, IDA of Kuna. Deze tabel beschrijft de documentatie van versie 7.0.0; oudere versies hebben minder tools.

### Wat kunnen de tools?

De geïnstalleerde versie 6.3.0 biedt **139 MCP-tools**. Op onze machine, met enkel Hopper ingesteld en nog geen bestand geopend, waren er 59 beschikbaar. De namen volgen een vast patroon van werkwoorden:

| Soort | Vraag | Voorbeelden |
|---|---|---|
| **inspect** | Wat is dit? | `inspect_managed_artifact`, `inspect_macho`, `inspect_plist`, `inspect_signature` |
| **list / search** | Waar moet ik kijken? | `list_procedures`, `search_strings`, `search_android_classes` |
| **analyze / decompile** | Wat doet deze functie? | `analyze_function`, `procedure_pseudo_code`, `batch_decompile` |
| **trace** | Hoe hangt het samen? | `trace_call_path`, `trace_application_feature`, `xrefs` |
| **observe / capture** | Wat gebeurt er tijdens het draaien? | `observe_native_calls`, `observe_web_session`, `capture_process_scenario` |
| **compare** | Wat is er veranderd? | `compare_application_versions`, `compare_functions`, `find_changed_behavior` |
| **annotate** | Wat heb ik begrepen? | `set_address_name`, `comment`, `annotate_native_function` |
| **verify** | Klopt mijn reconstructie? | `verify_reconstruction`, `build_reconstruction_obligation_ledger` |
| **bewijs en onbekenden** | Wat weet ik (niet)? | `export_evidence_bundle`, `record_unknown`, `list_unknowns` |

### Hoe verloopt een onderzoek?

De skill schrijft een werkwijze voor die sterk lijkt op deel 2:

1. **Routeer eerst.** Bepaal het soort doelwit en kies de passende ingang. Een ASAR gaat naar `analyze_javascript_application`, een .NET-assembly naar `inspect_managed_artifact`, een native bestand naar `open_binary`. Is er gewoon broncode, gebruik REA dan **niet**.
2. **Samenvatting eerst.** Begin met het kleinste nuttige overzicht. Herhaal geen identieke aanroepen.
3. **Volg één vraag** van ingang tot resultaat: string → cross-reference → functie → callers.
4. **Bevestig** met het soort bewijs dat de vraag vereist. "Dit gebeurt" vraagt runtimebewijs, statische code volstaat niet.
5. **Houd een register bij** van conclusies met Evidence-ID's, en van wat onbekend blijft.
6. **Sluit af**: is elke vraag beantwoord, deels beantwoord of open?

### Evidence: het hart van REA

Elke tool geeft een **Evidence-record** terug. Dit is een echt (ingekort) record uit onze proef:

```json
{
  "evidence_id": "ev_8cec38e319d9…",
  "subject": { "name": "rs-strip", "digest": { "sha256": "edae8516e7e7…" },
               "format": "mach-o", "architecture": "arm64" },
  "provider": { "id": "hopper", "name": "Hopper Disassembler" },
  "operation": "search_strings",
  "parameters": { "pattern": "AP-2026", "mode": "literal" },
  "normalized_result": [],
  "confidence": "observed",
  "authority": "shipped-artifact",
  "limitations": ["Results depend on Hopper's completed static analysis.", "…"]
}
```

| Veld | Waarom belangrijk? |
|---|---|
| `subject.digest` | Over **welk** bestand gaat dit? De hash bindt het bewijs aan exact die bytes |
| `provider` | **Wie** zegt dit? Een ander resultaat van Ghidra is mogelijk |
| `operation`, `parameters` | **Herhaalbaar**: dezelfde vraag opnieuw stellen |
| `confidence` | `observed` (gezien), `derived` (berekend), `inferred` (vermoed) |
| `authority` | Waar komt het vandaan: het bestand, of een runtimewaarneming? |
| `limitations` | Wat bewijst dit **niet**? |

Dit is een antwoord op een bekend probleem met AI: een taalmodel klinkt even zeker over wat het las als over wat het verzon. Door elke uitspraak aan een Evidence-ID te koppelen, kan een mens ze **nakijken**. Let wel: Evidence bewijst dat een *tool* iets meldde. Ze bewijst niet dat de tool gelijk heeft, en niet dat de *conclusie* van de agent klopt. Het record hierboven is daar het perfecte voorbeeld van: de string is "niet gevonden", en toch controleert het programma exact die code.

### Wat we zelf zagen

| Stap | REA-tool | Resultaat |
|---|---|---|
| C openen | `open_binary` | Mach-O, arm64, SHA-256 |
| Functies | `list_procedures` | 5 procedures, `main` heet `EntryPoint` |
| Decompileren | `procedure_pseudo_code` | Volledige logica en de code `AP-2026` |
| Rust openen | `binary_overview` | 711 procedures, 154 strings |
| Zoeken | `search_strings`, `search_procedures` | Niets gevonden voor "AP-2026" en "korting" |
| Decompileren (op gekend adres) | `procedure_pseudo_code` | 4.028 regels, logica in de eerste veertig, code als twee getallen |
| C# | `inspect_managed_artifact` | Volledige metadata zonder uitvoering; decompileert **geen** C# |

Eerlijke kanttekening: bij Rust gaven **wij** het adres op, want we hadden de niet-stripped versie ernaast. In het echt moet je die ene functie uit 711 zelf vinden.

### Reconstructie en verificatie

REA verkoopt zichzelf met *"See a feature you like. Understand how it works."* Een agent kan op basis van Evidence een **eigen implementatie** schrijven. De *reconstruction obligation ledger* houdt dan bij welke beweringen bewezen moeten worden. Een verplichting sluit pas als er een eigenaar, testgevallen én een geslaagde controle zijn, met bewijs van hetzelfde niveau als de oorspronkelijke waarneming. Zo toont het voorbeeld DX-Ball op de projectsite een teruggewonnen geluidsfunctie die met 3.205 gevallen van de originele x86-code vergeleken werd.

`verify_reconstruction` bewijst enkel de **opgegeven** gevallen, geen algemene gelijkheid. Dat staat ook zo in de documentatie.

### Grenzen en risico's

- **Lokaal, maar niet privé**: de analyse draait lokaal, maar de resultaten gaan naar de agent, en dus naar diens modelaanbieder.
- **Dynamische tools voeren uit**: `observe_native_calls` start het programma echt. Doe dat nooit met malware op je eigen toestel.
- **Niet alles werkt overal**: beschikbaarheid hangt af van besturingssysteem, engine en bestand. `binary_session` toont dat per tool, met reden.
- **Onbetrouwbare invoer**: strings in een binary zijn door een vreemde geschreven. Ze kunnen instructies voor de agent bevatten (**prompt injection**).
- **Namaak**: door de populariteit bestaan er kopieën van de repository. Installeer enkel vanaf de officiële bronnen (zie de les over supply chain).
- **Contextkost**: 139 tooldefinities en grote antwoorden kosten tokens. Eén aanroep van `binary_session` leverde bij ons 194.894 tekens op.
- **Disclaimer**: het project steunt uitdrukkelijk geen DRM-omzeiling, cheats, of het kopiëren van beschermde code en assets.

### Werkt het beter dan een agent zonder REA?

Dat is de vraag die een informaticus moet stellen. Er bestaan onafhankelijke metingen, en ze zijn **nuchter**:

- **rea-lab** (pablodiazjorge, Windows, REA 6.4.0): vijf vooraf geregistreerde studies, samen 482 runs met Claude Code. In **geen enkele** werd een significante winst in slaagkans gevonden. Studie 1: 28 van 30 crackmes opgelost, **mét en zonder** REA, maar met REA ongeveer dubbel zo traag en duurder. Studie 2 (moeilijker): 11 van 24 zonder, 4 van 24 met REA; dat verschil is niet significant (p = 0,092).
- **leanrea** (REA 6.5.0): 36 runs. Een skill van 8 KB met gewone commandoregeltools haalde 74/75 tegenover 75/75 voor REA, met 38% minder tijd en 35% minder kost. Beperkingen: drie herhalingen per cel, één model, één machine, en zonder Ghidra, Hopper en JADX in beide groepen. De maker heeft bovendien belang bij het resultaat.

Lees dat zorgvuldig. Het bewijst **niet** dat REA nutteloos is: de metingen gaan over oudere versies, kleine opgaven en één type agent, en ze meten slaagkans, niet de *controleerbaarheid* van het antwoord. Het bewijst wel dat "meer tools" niet vanzelf "beter resultaat" betekent. De samensteller van *awesome-reverse-engineer-anything* besluit: gebruik REA voor **gerichte vragen** op een gekend oppervlak, niet om open te verkennen.

**Kernpunt.** REA is een orchestration layer tussen een AI-agent en bestaande tools. De skill geeft de werkwijze, de MCP-server de tools, de provider doet het decompileren, en Evidence maakt het controleerbaar. Controleerbaar is niet hetzelfde als juist.

---

## Deel 9: Trend: AI-agents als reverse engineers

*Kernvraag: hoe goed zijn ze echt?*

### Het patroon van 2026

Een agent krijgt een decompiler als tool, meestal via MCP: `ida-pro-mcp` (ongeveer 13.600 sterren), `GhidraMCP` (ongeveer 12.100), of een bredere laag zoals REA. De agent leest pseudocode, volgt verwijzingen en hernoemt functies. Wat daarbij opvalt: een taalmodel is goed in precies het stuk dat een klassieke decompiler niet kan, namelijk **betekenis geven** (namen, doel, patronen).

### Wat zegt onderzoek?

| Studie | Opzet | Resultaat | Beperking |
|---|---|---|---|
| *Humans vs. Machines* (okt. 2026) | 9 modellen, 2 statische opgaven, vergeleken met de top 10 van 48 mensen | De drie sterkste modellen scoren op beide opgaven niet minder dan de topgroep (marge: 1 punt op 7). Geslaagde agents: 628 s en 666 s; mensen: 4.498 s en 2.797 s | Twee kleine opgaven, geen debugger, mogelijk in de trainingsdata |
| *Reveree* (sept. 2026) | 9 modellen, 88 CTF-opgaven | Het basismodel bepaalt het meest, prompting weinig. Fouten zitten bij het **begrijpen**; extra budget redt er weinig | CTF's zijn geen echte software |
| *SoK* (okt. 2026) | 45.000 stalen | Hercompileren lukt vaak, juist gedrag veel minder (zie deel 4) | |
| *CyberBinGym* (nov. 2026) | 100 echte lekken, stripped binaries zonder broncode | Beste agent vindt het lek in 88%, maakt een werkende exploit in 20% | Nieuwe preprint |

Opvallend gedragsverschil in *Humans vs. Machines*: agents springen voortdurend naar nieuwe code (*greedy fetching*) en keren zelden terug: op de eerste opgave was de revisit rate 8%, bij mensen 86%. Mensen herlezen, agents verzamelen.

### Gevolg 1: patches worden aanwijzingen

Bij **patch diffing** vergelijk je de versie vóór en na een update: het verschil toont waar het lek zat. CyberBinGym meet het effect: op een vergelijkbare deelverzameling van 20 taken stijgt de kans op een werkende exploit van 10% naar 25% als de agent ook de gepatchte binary krijgt. De tijd tussen patch en misbruik krimpt dus. Voor jou betekent dat: **updates sneller uitrollen**.

### Gevolg 2: obfuscation houdt minder lang stand

BinDeObfBench (april 2026) vond dat redeneermodellen robuust blijven bij zware obfuscation, en dat redeneervermogen en domeinkennis meer tellen dan de grootte van het model. Virtualization blijft moeilijk.

### Gevolg 3: herschrijven wordt goedkoop

In maart 2026 bracht de beheerder van de Python-bibliotheek **chardet** een volledig met AI herschreven versie uit, onder MIT in plaats van LGPL (later 0BSD). De oorspronkelijke auteur protesteerde: geen *clean room*, dus geen recht om de licentie te wijzigen. Volgens de bronnen die we raadpleegden heeft nog geen rechtbank zich uitgesproken. De technische vraag (kan het?) is beantwoord, de juridische (mag het?) niet.

### Waar agents falen

- **Hallucinaties**: een plausibele naam is nog geen juiste naam.
- **Decompilerfouten erven**: de agent redeneert verder op foute pseudocode (denk aan onze 4.028 regels).
- **Omvang**: in *Humans vs. Machines* paste 1,9% tot 39,1% van de gedecompileerde programma's niet in een context van één miljoen tokens, afhankelijk van de groep.
- **Dynamisch gedrag**: wat pas tijdens het draaien ontsleuteld wordt, ziet static analysis niet.
- **Manipulatie**: tekst in de binary kan de agent misleiden.

> **Case: een N64-game decompileren met agents.** Matching decompilation is de taak waar agents uitzonderlijk goed scoren. Chris Lewis liet Claude Code in een lus functies van *Snowboard Kids 2* matchen: een scorer kiest de volgende functie, de agent krijgt een tiental pogingen, de originele compiler vergelijkt byte per byte, en bij een match volgt een commit. Na 596 dagen (mei 2026) was de game voor 100% gedecompileerd (2.995 functies; de laatste tien loste de community op). Het eerste *Snowboard Kids* lukte daarna in 84 dagen met vier agents tegelijk; 4,8% van de matches had nog een expert nodig. Ter vergelijking: m2c alleen matchte 0,93% van de functies. Waarom werkt het hier zo goed? De compiler is een **automatisch orakel**: een poging is juist of fout, dus een hallucinatie wordt meteen betrapt. Maar matching is geen begrijpen: veel namen blijven gegenereerd.
>
> **De keerzijde.** In oktober 2026 zette de maker van decomp.dev, het scorebord van decomp-projecten, het af: het deed "more harm than good", met forks die andermans project met AI afwerkten en haastige ports. Een met agents gemaakte fork van *pokeheartgold* claimt een byte-identieke build; volgens die fork wil het originele team er niet mee geassocieerd worden. *Unleashed Recompiled* weigert elke bijdrage die met generatieve AI gemaakt is. Van wie is het resultaat, en wie draagt het juridische risico?

**Kernpunt.** AI maakt reverse engineering sneller en goedkoper, vooral op kleine, onbeschermde code. Begrijpen lukt veel vaker dan correct reconstrueren of exploiteren. Nakijken blijft mensenwerk.

---

## Deel 10: Trend: black-box reverse engineering met AI

*Kernvraag: kan je een programma nabouwen zonder erin te kijken?*

Tot nu toe keken we bijna altijd in het programma. De derde trend draait dat om: je kijkt enkel naar wat een programma doet, en een AI-agent bouwt het na. In oktober 2026 werd dat zichtbaar met PhotoCraft, een Photoshop-kloon in Rust die grotendeels door agents geschreven werd.

### White-box en black-box

| | White-box | Black-box |
|---|---|---|
| Waar kijk je naar? | De **code** zelf: machinecode, bytecode | Enkel het **gedrag**: invoer, uitvoer, bestanden, netwerk, documentatie |
| Gereedschap | Disassembler, decompiler, debugger | Tests, logs, observatie, differential testing |
| Wat leer je? | **Hoe** het werkt | **Wat** het doet |
| Voorbeelden | Diablo, Mario 64, Snowboard Kids | Wine, Samba, Ruffle, PhotoCraft |
| EU-recht | Art. 6: strikt, enkel voor interoperabiliteit | Art. 5(3): mag, ook als de licentie het verbiedt |

Samba, de software waarmee Linux met Windows-netwerkschijven praat, is een klassiek voorbeeld van black-box: Andrew Tridgell bekeek in de jaren negentig het netwerkverkeer van Windows, pakket per pakket, en bouwde het protocol na.

Het belangrijkste idee is het **oracle**: iets dat voor elke invoer zegt wat het juiste antwoord is. Bij black-box reverse engineering is dat het origineel zelf. Je maakt een invoer, voert die uit in het origineel en in de nabouw, en vergelijkt de uitvoer. Een verschil is een bug in de nabouw, of een stuk gedrag dat nog nergens beschreven stond. Dat heet **differential testing**. Bij matching decompilation (deel 3) was de compiler het oracle. Hier is het het programma. Die lus is saai, eindeloos en goed controleerbaar, en daardoor zeer geschikt voor agents.

### Clean room design

Clean room design is een manier om een team te organiseren zodat je achteraf kan **bewijzen** dat je niets gekopieerd hebt.

1. **Team A** ("vuil") bestudeert het origineel en schrijft een specificatie van het gedrag, zonder code, namen of tekst over te nemen.
2. Iemand, vaak een jurist, **controleert** dat er niets doorsijpelt.
3. **Team B** ("schoon") heeft het origineel nooit gezien en bouwt enkel met de specificatie.

Waarom? Auteursrecht beschermt de uitdrukking (code), niet het idee (gedrag) (art. 1(2) van de Softwarerichtlijn). Team B kan aantonen dat zijn code onafhankelijk ontstond. De klassieker: in 1984 bouwde Phoenix Technologies zo een BIOS die zich gedroeg als die van IBM, en maakte daarmee de markt van IBM-compatibele pc's mogelijk.

Wat clean room **niet** oplost: octrooien (ook wie een uitvinding opnieuw uitvindt, schendt het octrooi), merken, informatie die team A onrechtmatig verkreeg (zoals gelekte code), en in de VS een contract dat reverse engineering verbiedt.

**Kernpunt.** Clean room is een proces dat je moet kunnen aantonen, geen eigenschap van de code.

### Clean room met agents: drie nieuwe vragen

Met agents worden de teams aparte agentsessies (een die observeert, een die bouwt), wordt de muur een verzameling regels, aparte sessies en logs, en duurt het werk weken in plaats van jaren. Maar er komen drie vragen bij:

1. **Het geheugen van het model.** Zat de originele code, gelekte code of een GPL-kloon in de trainingsdata? Dan was de bouwende agent misschien nooit "schoon" (zie chardet in deel 9).
2. **Wie controleert de muur?** Een agent kan een regel negeren of zich vergissen. Een verklaring dat iets clean room is, is geen bewijs; je hebt logs nodig die iemand anders kan nakijken.
3. **Wat is nog observeren?** Een venster bekijken wel. Maar strings uit de binary lezen, een instellingenbestand in de installatiemap openen, of duizenden uitvoerbestanden meten en daar parameters op fitten? De grens tussen black-box en white-box vervaagt.

> **Case: PhotoCraft.** Op 30 september 2026 verscheen de eerste commit van PhotoCraft, een "clean-room reimplementation of Adobe Photoshop, rebuilt in pure Rust" van ArtCraft (Brandon Thomas). Binnen enkele weken volgden klonen van Illustrator, Premiere, Lightroom, Acrobat, After Effects en InDesign; de samenvatting van Thomas, "software is over", ging viraal. Volgens het project werkten ongeveer acht Claude Opus 5.5-agents tegelijk; de eigen planning schatte 140 tot 220 agent-uren voor 95% van de functies (een schatting, geen gemeten verbruik). Op 5 december 2026 had de repository ongeveer 83.000 sterren, 20.500 commits en meer dan 650 bijdragers. Elke menuoptie is een van meer dan 500 commando's die de UI, de CLI en een MCP-server delen, zodat een agent het hele programma kan bedienen. De makers meten zelf dat ongeveer 76% van de functies van Photoshop in een of andere vorm bestaat, maar dat het voor ongeveer 45% klaar is voor dagelijks professioneel werk (early alpha). Op 5 oktober tweette Eric S. Raymond: "The end of software secrecy is almost upon us"; enkel software achter een netwerkverbinding zou geheim blijven.
>
> **De muur.** De standaard van het project (`standards/clean-room.md` in storytold/craft-contrib) kent twee rollen die één sessie nooit samen mag hebben. De *Observer* bedient Photoshop, met enkel eigen invoer en screenshots van het venster, en schrijft alleen een gedragsspecificatie; hij mag niet instrumenteren (geen debugger, geheugen of netwerkverkeer) en niets uit de installatie lezen of decompileren. De *Implementer* schrijft code, mag Photoshop niet bedienen of de installatie lezen, en werkt met die specificaties, publieke documentatie en formaatspecificaties; GPL-code lezen is verboden. Twee regels beantwoorden de vragen hierboven rechtstreeks: "You MUST NOT use remembered knowledge of a proprietary product's internals" en "A statement that code is clean-room is not evidence." Het slimste stuk is het oracle: een PSD-bestand bevat naast de lagen ook het samengestelde beeld zoals Photoshop het berekende. Elke PSD die ooit met Photoshop werd opgeslagen, is dus een gratis test; op de eigen verzameling Photoshop-bestanden klopte de render in oktober voor 145 van de 258.
>
> **Kritisch bekeken.** Raymond opperde volgens verslagen dat Photoshop eerst gedecompileerd werd; bewijs is er niet. IQ Source schreef: "I did not find that separation documented. I did not find evidence it was broken, either." OMG! Ubuntu merkte op dat dezelfde functie op dezelfde plaats nog geen zelfde uitvoer is, en testers meldden dat Japanse invoer niet werkte. Interessanter zijn de eigen documenten: om de voortgang te meten werd de installatie van Photoshop 2026 geïnspecteerd (het bestand met standaardsneltoetsen, de vlaggen van de formaat-plug-ins, strings in het hoofdprogramma), terwijl de Observer-regel net verbiedt om in de installatie te lezen. De naamregel verbiedt handelsnamen van andere bedrijven, maar de README noemt "Content-Aware Move" en "Select Subject". En metingen van de uitvoer waarop je een model fit, "need their own decision": ook voor de makers een open vraag. Het besluit is niet dat PhotoCraft fout zit, wel dat clean room een proces is dat je moet kunnen aantonen.

> **Case: de ironie van "alles herschrijven in Rust".** Een satirische tweet van @Tmeister ("Go rewritten in Rust. 0% faster. 100% more Rust.") toont 53 keer langere compileertijden, 17,8 keer meer hype en als reden om te herschrijven: "everyone else did". Benchmarks verzonnen, maar volgens de tweet wel echt 7,34 miljard tokens en meer dan 2.000 dollar. De ironie in deze les: Ruffle, dirplayer-rs, PhotoCraft en het DOS-spel van Raymond werden allemaal Rust, terwijl gestripte Rust (deel 4) zelf een van de moeilijkste talen is om te reverse engineeren. Drie echte verhalen: Claude zette Bun, de runtime onder Claude Code, in mei 2026 om van Zig naar Rust (2.188 bestanden, ongeveer een miljoen regels), met als kritiek dat oude tests aangepast werden tot ze slaagden en dat de code veel `unsafe` gebruikt. In Ubuntu 25.10 gaf de nieuwe Rust-versie van `date` in een bepaald geval altijd de huidige datum terug, waardoor automatische updates niet meer werkten: geheugenveilig is niet hetzelfde als correct. En Microsoft herschreef de TypeScript-compiler in Go, niet in Rust, omdat de structuur van de code zo behouden bleef. **De les:** elke rewrite is black-box reverse engineering van je eigen voorganger. De taal is het makkelijke deel, het gedrag het moeilijke, en de tests zijn je oracle: pas je ze aan tot de nieuwe versie slaagt, dan heb je geen bewijs meer dat ze hetzelfde doet.

**Kernpunt.** Black-box reverse engineering met AI maakt nabouwen goedkoop en is in Europa grotendeels toegelaten. De moeilijke vraag verschuift van "kan het?" naar "kan je aantonen hoe je het deed?".

---

## Deel 11: Wet, ethiek en conclusie

*Kernvraag: wat mag?*

> Dit is geen juridisch advies. Twijfel je, vraag het aan een jurist.

### Europees recht

De **Softwarerichtlijn 2009/24/EG** regelt dit voor de EU; België zette ze om in boek XI van het Wetboek van economisch recht.

| Wat | Mag het? | Waar |
|---|---|---|
| **Observeren, bestuderen, testen** tijdens normaal gebruik | Ja, wie het programma mag gebruiken. Een contract kan dit **niet** verbieden | art. 5(3) en 8 |
| **Fouten herstellen**, ook door te decompileren | Ja voor de rechtmatige verkrijger, voor zover nodig en binnen de contractvoorwaarden | art. 5(1); HvJ, *Top System* (C-13/20, 6 oktober 2021) |
| **Decompileren voor interoperabiliteit** | Ja, onder strikte voorwaarden. Een contract kan dit **niet** verbieden | art. 6 en 8 |
| De resultaten gebruiken voor een **in wezen gelijkaardig programma** | **Nee** | art. 6(2) |

De voorwaarden van artikel 6, samengevat: (a) je hebt een recht om het programma te gebruiken; (b) de informatie was niet al gemakkelijk beschikbaar; (c) je beperkt je tot de delen die nodig zijn voor de interoperabiliteit. En de decompilatie moet **onmisbaar** zijn voor een onafhankelijk gemaakt programma.

*Top System tegen de Belgische Staat* is een Belgische zaak: de overheid had een onderdeel gedecompileerd om een fout uit te schakelen. Het Hof oordeelde dat dat mag zonder aan artikel 6 te voldoen, maar niet als je de broncode al op een andere rechtmatige of contractuele manier kan krijgen, en niet voor andere doelen.

### Andere grenzen

- **Auteursrecht** beschermt de *uitdrukking* (de code), niet het *idee* (de functionaliteit). Gedecompileerde code overnemen is dus iets anders dan een idee herbouwen.
- **Technische beschermingsmaatregelen** (DRM) omzeilen is apart verboden.
- **Bedrijfsgeheimen**, **octrooien**, **gebruiksvoorwaarden** van online diensten en **computercriminaliteit** (inbreken in andermans systeem) staan los van de Softwarerichtlijn.
- **Clean room**: team A beschrijft het gedrag, team B bouwt enkel op basis van die beschrijving. Bij een AI-agent is het moeilijk te bewijzen dat het model de originele code nooit zag.

> **Case: dezelfde daad, ander recht.** In de VS oordeelde het hof in *Sega v. Accolade* (1992) dat disassembleren om compatibele games te maken *fair use* is, en in *Sony v. Connectix* (2000) hetzelfde voor een PlayStation-emulator. Maar in *Blizzard v. bnetd* (*Davidson v. Jung*, 2005) verloren de makers van een nagebouwde Battle.net-server: ze hadden een licentie aanvaard die reverse engineering verbood ("contractually accepted restrictions"), en het omzeilen van de CD-key-controle viel onder de DMCA. In de EU zou die contractclausule volgens **artikel 8** nietig zijn voor zover ze ingaat tegen artikel 5(2), 5(3) of 6.
>
> **Case: reverse engineering voor de rechter.** Dmitry Sklyarov werd in 2001 na een presentatie op DEF CON gearresteerd voor software die de beveiliging van Adobe-eBooks verwijderde; ElcomSoft werd in 2002 vrijgesproken. Take-Two daagde de makers van re3/reVC (reconstructies van GTA III en Vice City) voor de rechter; dat eindigde in 2023 in een geheime schikking. Bungie kreeg $4,4 miljoen van cheatverkoper AimJunkies (arbitrage, bevestigd in 2024), wiens ontwikkelaar getuigde dat hij reverse-engineeringtools aan het proces van Destiny 2 koppelde: schending van de licentie en van de DMCA. Activision kreeg $14,5 miljoen van EngineOwning ($200 maal 72.328 downloads). Nintendo schikte in 2024 met de Switch-emulator Yuzu voor $2,4 miljoen, omdat die de decryptiesleutels van de console nodig had. Het patroon: zelden "decompileren" op zich, bijna altijd beveiliging omzeilen, een contract of verspreiding van code en assets. En veel schikkingen, dus weinig precedenten.

> **Case: mag je Photoshop nabouwen?** Het belangrijkste precedent is Europees: in *SAS Institute v. World Programming* (HvJ C-406/10, 2 mei 2012) bouwde WPL de software van SAS na door de leereditie te observeren en te testen. Het Hof oordeelde dat de functionaliteit van een programma, de programmeertaal en de bestandsformaten niet door het auteursrecht beschermd zijn, en dat een licentie dat observeren (art. 5(3)) niet kan verbieden. In de VS oordeelde het hof in *Lotus v. Borland* (1995) dat de menustructuur van Lotus 1-2-3 een bedieningsmethode is en geen beschermde expressie, en in *Google v. Oracle* (2021) dat het kopiëren van ongeveer 11.500 regels Java-API-declaraties fair use was. Gedrag, functies, menu-indeling en het lezen en schrijven van PSD mogen dus; code, iconen, artwork en merknamen niet, en octrooien blijven gelden. Let op: art. 5(3) en 6 beschermen enkel wie het programma **rechtmatig** gebruikt. Een gelekte build, zoals bij GTA VI, valt erbuiten.

### Ethiek in vijf vragen

1. Heb ik het **recht** om dit bestand te onderzoeken?
2. Wat is mijn **doel**, en heb ik er reverse engineering voor nodig?
3. **Waar** doe ik het? (Malware: enkel in een geïsoleerde VM.)
4. Wat doe ik met wat ik vind? (Lek: **gecoördineerd melden**. In België is het CCB het aanspreekpunt.)
5. **Wie** krijgt mijn gegevens te zien, ook de AI-aanbieder?

### Wat neem je mee als ontwikkelaar?

- Ga ervan uit dat **alles wat je levert, gelezen kan worden**.
- Geen geheimen in de client; beslissingen op de server.
- Strip release-builds, lever geen source maps.
- Obfuscation is een laagje, geen muur.
- Installeer updates snel: patches verraden lekken.
- Controleer je eigen build zoals een aanvaller dat zou doen. Dat is meteen het beste legale oefenterrein.

### Begrippenlijst

| Begrip | Betekenis |
|---|---|
| **Reverse engineering** | Een afgewerkt product onderzoeken om te begrijpen hoe het werkt |
| **Disassembler** | Zet machinecode om naar assembly |
| **Decompiler** | Reconstrueert hogere code (pseudocode) uit machinecode of bytecode |
| **Pseudocode** | C-achtige reconstructie; geen originele broncode |
| **Static analysis** | Onderzoek zonder het programma uit te voeren |
| **Dynamic analysis** | Onderzoek tijdens de uitvoering |
| **Symbool** | Naam van een functie of variabele in een binary |
| **Strippen** | Symbolen en debuginfo verwijderen |
| **Cross-reference (xref)** | Plaats in de code die naar een adres, functie of string verwijst |
| **Control-flow graph (CFG)** | Graaf van codebasic blocks en jumps |
| **Mangling** | Namen coderen met extra informatie (crate, types) |
| **Ownership** | Rust-regel: elke waarde heeft precies één eigenaar |
| **Borrowing** | Een waarde lenen: veel lezers of één schrijver |
| **Lifetime** | Hoe lang een reference geldig is; bestaat enkel bij het compileren |
| **Monomorphization** | Per type een aparte kopie van een generieke functie maken |
| **Discriminant / niche** | Hoe een enum in het geheugen aangeeft welke variant het is |
| **Panic** | Onherstelbare fout in Rust |
| **Crate** | Een Rust-bibliotheek of -programma |
| **LTO** | Link-time optimization: optimaliseren over bestanden en crates heen |
| **Inlining** | De inhoud van een functie op de plaats van de aanroep zetten |
| **Bytecode** | Instructies voor een virtuele machine |
| **Metadata** | Namen en types die het platform in het bestand bewaart |
| **NativeAOT** | .NET vooraf naar machinecode compileren |
| **IL2CPP** | Unity-techniek die C# via C++ naar machinecode omzet |
| **ASAR** | Archiefformaat van Electron-apps |
| **Obfuscation** | Code bewust moeilijk leesbaar maken met behoud van gedrag |
| **Control-flow flattening** | De structuur verbergen in één grote state machine |
| **Opaque predicate** | Voorwaarde met vaste uitkomst die moeilijk te bewijzen is |
| **Packer** | Verpakt code gecomprimeerd of versleuteld |
| **Virtualization (bescherming)** | Code omzetten naar een eigen, onbekende bytecode |
| **White-box / man-at-the-end** | De aanvaller bezit het toestel waarop de code draait |
| **Virtual black-box** | Ideaal van perfecte obfuscation; in het algemeen onmogelijk |
| **Patch diffing** | Twee versies vergelijken om een reparatie te vinden |
| **FLIRT-signature** | Patroon waarmee IDA bibliotheekfuncties herkent |
| **REA** | Orchestration layer die RE-tools via MCP en CLI aan AI-agents geeft |
| **Skill** | Instructies (Markdown) voor een AI-agent |
| **MCP** | Protocol waarmee een agent tools ontdekt en aanroept |
| **Provider (REA)** | Engine die het decompileren doet: Hopper, Ghidra, IDA of Kuna |
| **Evidence (REA)** | Resultaat met herkomst, hash, zekerheid en beperkingen |
| **Black-box reverse engineering** | Een programma onderzoeken door enkel het gedrag te observeren (invoer, uitvoer, bestanden, netwerk), zonder in de code te kijken |
| **Oracle** | Iets dat voor elke invoer het juiste antwoord geeft; bij black-box RE het origineel zelf |
| **Differential testing** | Dezelfde invoer aan origineel en nabouw geven en de uitvoer vergelijken |
| **Clean room design** | Team A beschrijft het gedrag zonder code, team B bouwt enkel met die beschrijving en zag het origineel nooit |

### Conclusie

1. **Compileren gooit informatie weg**; een decompiler reconstrueert en kan zich vergissen.
2. **Metadata bepaalt de moeilijkheid**: bytecode is bijna open, stripped Rust is zwaar.
3. **Rust verbergt veel door omvang en optimalisatie**, maar niet de logica.
4. **Bescherming koopt tijd**; enkel wat je niet levert, is veilig.
5. **Perfecte obfuscation bestaat niet** in het algemeen, en de processor moet de code kunnen lezen.
6. **REA verbindt agents met bestaande tools** en maakt resultaten controleerbaar, maar garandeert geen juistheid.
7. **AI verlaagt de kost** van reverse engineering; daardoor verschuiven ook beveiliging en recht.
8. **Black-box en clean room**: nabouwen zonder in de code te kijken mag grotendeels, maar je moet het proces kunnen aantonen.

---

## Bronnen

**Eigen proef (30/11/2026):** `bron/voorbeelden/` (broncode en `meet.sh`), REA 6.3.0 met Hopper, rustc 1.99.1, Apple clang 21, .NET SDK 10, JDK 21, Python 3.15.

**Rust**
- Cargo Book, *Profiles*: doc.rust-lang.org/cargo/reference/profiles.html
- Rust Blog, *Switching to v0 mangling on nightly* (20/11/2025)
- Microsoft Security Blog, *Unveiling RIFT: Enhancing Rust malware analysis through pattern matching* (27/06/2025)
- Z. Zhou, *Decompiling Rust: An Empirical Study of Compiler Optimizations and Reverse Engineering Challenges*, arXiv 2507.18792 (07/2025)
- Hex-Rays, *IDA 9.5* release (26/10/2026)

**Theorie en bescherming**
- B. Barak e.a., *On the (Im)possibility of Obfuscating Programs*, CRYPTO 2001, ePrint 2001/069
- A. Jain, H. Lin, A. Sahai, *Indistinguishability Obfuscation from Well-Founded Assumptions*, ePrint 2020/1003
- A. Sudhir e.a., *Pushan: Trace-Free Deobfuscation of Virtualization-Obfuscated Binaries*, arXiv 2603.18355 (03/2026)
- L. Hu e.a., *Can LLMs Deobfuscate Binary Code?* (BinDeObfBench), arXiv 2604.08083 (04/2026; enkel abstract geraadpleegd)

**AI en reverse engineering**
- S. Doria e.a., *Humans vs. Machines: A Comparison With AI Agents in Software Reverse Engineering*, arXiv 2610.14960 (10/2026)
- H. Benkraouda e.a., *Reveree: Diagnosing LLM Reverse-Engineering Agents*, arXiv 2609.01185 (09/2026)
- V. Kohli e.a., *SoK: Are LLMs Reliable at Source Code Recovery?*, arXiv 2610.11556 (10/2026)
- L. A. Wijayadi e.a., *CyberBinGym: Can AI Agents Turn Binary Patches into Real Exploits?*, arXiv 2611.10723 (11/2026)
- I. Mandel e.a., *Cheap Reverse Engineering and What It Will Do*, arXiv 2610.35633 (10/2026; enkel abstract geraadpleegd)

**REA**
- github.com/morluto/rea: README, CHANGELOG, DISCLAIMER en `docs/` (commit 6af7a04, 30/11/2026); rea.tools
- De skill `reverse-engineer-anything` (SKILL.md en references, versie 6.3.0)
- github.com/pablodiazjorge/rea-lab; github.com/aicodeking/leanrea; samenvattingen in github.com/AIshihzong/awesome-reverse-engineer-anything (niet-officieel)

**Tools**
- Ghidra releases (12.2 op 22/10/2026), ida-pro-mcp, GhidraMCP, JADX, ILSpy: GitHub, geraadpleegd op 30/11/2026

**Cases: games**
- t0st, *How I cut GTA Online loading times by 70%*, nee.lv (28/02/2021); Game Developer (15/03/2021)
- github.com/n64decomp/sm64 (Makefile); github.com/simonlindholm/decomp-permuter; TorrentFreak (08/05/2020)
- github.com/diasurgical/devilution (README)
- github.com/N64Recomp/N64Recomp; github.com/hedge-dev/XenonRecomp; github.com/hedge-dev/UnleashedRecomp
- fabricmc.net/2025/10/31/obfuscation.html; minecraft.wiki, *Java Edition 26.1-snapshot-1*
- W. M. Volckmann II, *Revenue effects of Denuvo digital rights management on PC video games*, Entertainment Computing 52 (2025), doi 10.1016/j.entcom.2024.100885; heise (2024)
- Tom's Hardware, *A brief history of Denuvo DRM and the new hypervisor bypass* (08/04/2026); TorrentFreak (31/03/2026, 14/09/2026); Guru3D (07/2026)
- Riot Games, *Demolishing wallhacks with Valorant's fog of war* (14/04/2020), *Closing the Pre-Boot Gap* (18/12/2025), *Vanguard On-Demand* (24/06/2026)
- Windows Experience Blog (26/06/2025, 17/11/2026); GamingOnLinux (31/10/2024); Game Developer (27/04/2016)
- 27C3, *Console Hacking 2010* (fail0verflow); ReSwitched, *Fusée Gelée* (23/04/2018); Nintendo Life (11/2026)
- C. Lewis, blog.chrislewis.au (27/11/2025, 17/05/2026, 26/08/2026); decomp.dev; XDA Developers (10/2026)
- Video Game History Foundation, *87% Missing* (10/07/2023); Europese Commissie, antwoord op *Stop Destroying Videogames* (16/06/2026)

**Cases: Adobe**
- Adobe, *Flash Player EOL*; ruffle.rs/blog (04/11/2026); github.com/ruffle-rs/ruffle (CONTRIBUTING.md, tests/README.md); opencollective.com/ruffle; itch.io (11/2026)
- github.com/ProjectorRays/ProjectorRays; github.com/igorlira/dirplayer-rs; scummvm.org (14/12/2023)
- github.com/ValveSoftware/wine/pull/310; gitlab.winehq.org/wine/wine MR 10004; Wine Clean Room Guidelines
- Adobe Photoshop File Formats Specification; docs.krita.org (PSD); G. Vandor, gergelyv.substack.com (12/2024); TechRadar (02/2026)
- Zscaler, *Hacking Team leak: Flash 0-day* (07/2015)

**Trend 3: black-box, clean room, PhotoCraft en Rust**
- A. Tridgell, *How Samba was written* (08/2003)
- github.com/storytold/photocraft: README, AGENTS.md, ROADMAP.md, docs/target-app-parity.md, docs/roadmap.md (geraadpleegd op 05/12/2026); github.com/storytold/craft-contrib, standards/clean-room.md
- Flowtivity, *Someone Rebuilt Adobe in Rust with AI Agents* (08/10/2026); OMG! Ubuntu, *PhotoCraft is an open-source, AI-built clone of Photoshop* (10/2026); IQ Source, *A Photoshop Clone From Public Specs* (15/10/2026); HoangYell, *PhotoCraft explained* (07/10/2026); explainx.ai (10/2026)
- E. S. Raymond, x.com/esrtweet (05/10/2026)
- x.com/Tmeister (tweet "Go rewritten in Rust"); heise, *AI Porting: Claude Rewrites Bun Codebase in Rust* (15/05/2026); OMG! Ubuntu over de `date`-bug in Ubuntu 25.10 (10/2025); Microsoft, *A 10x Faster TypeScript* (11/03/2025)

**Praktijk: GTA VI**
- github.com/github/dmca: 2026/11/2026-11-18-take-two*.md, 2026-11-24-take-two.md, 2026/12/2026-12-01-take-two*.md, 2026-12-03-take-two*.md
- github.com/fxceless/blackbebec (docs/architecture.md, docs/findings.md, 04/12/2026); github.com/ProjectLeonida/Mandy-MacOS (README, INTERFACES.md); github.com/ItsNotRexed/Hookshot; github.com/boykopovar/AnyPS5
- Notebookcheck (22/11, 23/11, 01/12/2026); heise (11/2026); Decrypt (24/11/2026); XDA Developers (12/2026); Wccftech (23/11/2026); Video Games Chronicle (11/2026); Game Developer (11/2026); PC Games Hardware (12/2026); Windows Latest (28/11/2026); Engadget (08/2026)
- Daily Caller (25/11/2026); Bitdefender (26/11/2026); PC Guide (TrojanPony, 12/2026); JokingJoystick (25/11/2026)
- Beyond the Stack, *Reverse-engineering GTA 6* (hashnode, ongedateerd; vertrekpunt, zonder bronnen)

**Cases: recht**
- *Sega v. Accolade*, 977 F.2d 1510 (9th Cir. 1992); *Sony v. Connectix*, 203 F.3d 596 (9th Cir. 2000); *Davidson & Associates v. Jung*, 422 F.3d 630 (8th Cir. 2005)
- *United States v. Elcom Ltd.* (N.D. Cal. 2002); TorrentFreak over re3 (2023), AimJunkies (2023, 2024), EngineOwning (2024); Nintendo Life over Yuzu (03/2024)

**Recht**
- Richtlijn 2009/24/EG, artikelen 5, 6 en 8
- Hof van Justitie, C-13/20 *Top System* (06/10/2021), ECLI:EU:C:2021:811
- H. Meeker, *The Chardet Controversy: Open Source and the AI Clean Room* (09/04/2026)
- Hof van Justitie, C-406/10 *SAS Institute v. World Programming* (02/05/2012); *Lotus v. Borland*, 49 F.3d 807 (1st Cir. 1995); *Google v. Oracle*, 593 U.S. 1 (2021)
