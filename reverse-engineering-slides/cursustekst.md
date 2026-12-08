# Reverse engineering: van machinecode terug naar betekenis

**Cursustekst bij de les voor het vak Software Trends (AP Hogeschool, Toegepaste Informatica)**
Academiejaar 2026–2027 · stand van zaken: 5 december 2026

---

## Leerdoelen en lesplan

Na deze les kan je:

1. uitleggen wat Rust belooft, wat ownership, borrowing, `Option` en `Result` zijn, Rust vergelijken met C/C++ en talen met een garbage collector, vier redenen geven waarom bestaande software naar Rust herschreven wordt, en uitleggen wat de compiler en `strip` met je code doen;
2. zeggen wat reverse engineering is, waarvoor het nuttig is en waarvoor het misbruikt wordt;
3. disassembler en decompiler, statische en dynamische analyse onderscheiden (met een use case en een blinde vlek van elk), uitleggen wanneer versleutelen helpt en wanneer niet, en de aanpak in vier stappen beschrijven;
4. uitleggen waarom compileren informatie weggooit, talen op de ladder plaatsen, en zeggen waarom gestripte Rust zo moeilijk is;
5. met een threat model beschermingstechnieken beoordelen (ook anti-debugging), uitleggen waarom bescherming nooit volledig lukt, en zeggen wat je in de praktijk doet, ook voor een webapp, een mobiele app en een API;
6. het juiste soort gereedschap kiezen voor een bestand;
7. beoordelen hoe goed AI-agents reverse engineeren, uitleggen waarom patches lekken verraden, uitleggen wat post-quantum cryptografie is en waarom de overstap nu dringend is, uitleggen wat REA doet, en waarom controleerbaar niet hetzelfde is als juist;
8. white-box en black-box, het oracle en clean room uitleggen, de drie nieuwe vragen bij een clean room met agents benoemen, en de Europese regels samenvatten.

**Voorkennis.** Je kan programmeren in minstens één taal. Voorkennis van Rust, C, assembly of reverse-engineeringtools is niet nodig: de les blijft bij ideeën en verhalen.

**Kernbegrippen en cases.** Slides met *Kernbegrip* rechtsboven bevatten examenstof. Slides met een blauw label **CASE** tonen een begrip in de praktijk, vooral uit games en uit software van Adobe. De cijfers uit een case moet je niet kennen, het begrip dat ze illustreert wel. In deze tekst staan de cases in kaders die beginnen met **Case**.

| Deel | Onderwerp | Richttijd | Kernvraag |
|---|---|---|---|
| | Intro en het lopende voorbeeld | 5 min | Kan iemand met enkel de app een geheime code vinden? |
| 1 | De basis van Rust, en waarom iedereen ernaar herschrijft | 20 min | Wat belooft Rust, en wat doet de compiler ermee? |
| 2 | Wat is reverse engineering? | 18 min | Hoe ga je van een programma naar begrip, en waarom zou je? |
| 3 | Waarom is het moeilijk? | 12 min | Wat gaat er verloren, en waarom is de ene taal opener dan de andere? |
| 4 | Kan je je software beschermen? | 15 min | Wat helpt, tegen wie, en waarom nooit volledig? |
| | Praktijk: web- en mobiele apps | 12 min | Wat ziet iemand van jouw webapp, mobiele app en API? |
| | Praktijk: GTA VI, een console-exclusive op pc? | 8 min | Wat gebeurt er als een console eigenlijk een pc is? |
| 5 | Het gereedschap | 9 min | Welke tool voor welk bestand? |
| | Praktijk: Adobe-software die blijft leven | 6 min | Hoe herbouw je een programma dat zijn maker heeft opgegeven? |
| | Trend 1: AI-agents als reverse engineers | 18 min | Hoe goed zijn ze echt? |
| | Trend 2: black-box reverse engineering met AI | 12 min | Kan je een programma nabouwen zonder erin te kijken? |
| | Recht, begrippen en conclusie | 12 min | Wat mag, en wat neem je mee? |

Samen ongeveer 145 minuten, vragen inbegrepen. Is de tijd krap, dan kan je de praktijkblokken over GTA VI en Adobe inkorten zonder dat het verhaal breekt.

### Het lopende voorbeeld

De hele les gebruikt één klein programma. Een webshop-app berekent korting. Een klant met meer dan 100 punten krijgt 10% korting. Wie de geheime code `AP-2026` kent, krijgt er 25% bij. Je hoeft C niet te kennen: lees het als pseudocode, met twee `if`'s en een vergelijking van tekst.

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

De vraag doorheen de les: **kan iemand die enkel de geïnstalleerde app heeft, de geheime code terugvinden?** Het korte antwoord is ja. De rest van de les gaat over hoe, waarom het in de ene taal moeilijker is dan in de andere, en wat je als ontwikkelaar kan doen. Een verklapper: verstoppen is niet het antwoord.

De metingen van dit voorbeeld zijn zelf uitgevoerd op 30 november en 1 december 2026 (macOS op ARM64, rustc 1.99.1, Apple clang 21, Hopper). Broncode en meetscript staan in `bron/voorbeelden/`. Eén klein programma op één platform is een illustratie, geen algemene wet.

De rode draad: **compileren gooit informatie weg, maar nooit het gedrag**. Wie genoeg tijd heeft, kan dat gedrag terugvinden. En AI maakt die tijd korter.

---

## Deel 1: De basis van Rust

Waarom Rust? Rust is een van de populairste nieuwe talen voor systeemsoftware: Windows, Linux, Android en browsers gebruiken het. Veel bedrijven herschrijven nu zelfs bestaande software naar Rust. En gecompileerde Rust is een van de moeilijkste dingen om terug te lezen. Als je begrijpt waarom, begrijp je reverse engineering.

### Wat is Rust?

**Rust** is een gecompileerde taal, zoals C en C++, met één grote belofte: **geheugenveilig zonder garbage collector**.

In C beheer je het geheugen zelf. Vergeet je het vrij te geven, dan lekt het. Gebruik je het nog na het vrijgeven, dan heb je een beveiligingslek: de oorzaak van een groot deel van alle lekken in Windows en Chrome. Java en C# ruimen op met een garbage collector tijdens het draaien. Rust kiest een derde weg: de **compiler** controleert vooraf wie eigenaar is van welk stuk geheugen, en voegt zelf de opruimcode toe.

| | C / C++ | Java / C# | Rust |
|---|---|---|---|
| Wie ruimt geheugen op? | De programmeur | Garbage collector, tijdens het draaien | De **compiler** voegt het opruimen toe |
| Fout met geheugen | Compileert gewoon, crasht of lekt later | Voorkomen door de runtime | **Compileert niet** |
| Wat lever je aan de gebruiker? | Machinecode | Bytecode, **met namen en types** | Machinecode |

Onthoud vooral de laatste rij. **Bytecode** bevat nog namen en types, **machinecode** enkel instructies voor de processor. Wat je levert, bepaalt straks hoe gemakkelijk iemand je programma kan teruglezen.

### Ownership en borrowing

Het hart van Rust zijn twee regels.

**Ownership.** Elke waarde heeft precies één eigenaar. Verdwijnt de eigenaar, dan wordt de waarde opgeruimd.

```rust
fn main() {
    let a = String::from("Noor");
    let b = a;        // b is nu eigenaar
    println!("{a}");  // compile error E0382
}
```

In Java zouden `a` en `b` naar hetzelfde object wijzen. In Rust verhuist het eigendom: `b` is nu eigenaar en `a` is ongeldig, dus wie `a` nog gebruikt, krijgt een compileerfout. Waarom zo streng? Anders zouden `a` en `b` op het einde allebei dezelfde tekst opruimen, in C een klassiek beveiligingslek.

**Borrowing.** Je kan een waarde ook uitlenen: om te lezen met `&`, of om te schrijven met `&mut`. De regel: **veel lezers tegelijk, of één schrijver, nooit allebei**. Denk aan een gedeeld document: iedereen mag samen lezen, maar wie schrijft, moet alleen zijn. De compiler controleert dat.

```rust
fn main() {
    let mut c = String::from("Noor");
    let lees = &c;         // lezen
    println!("{lees}");
    let schrijf = &mut c;  // schrijven
    schrijf.push('!');
}
```

> **Belangrijk voor deze les.** Wat blijft er van ownership en borrowing over in het gecompileerde programma? **Niets.** Al die controles zijn bewijzen voor de compiler en verdwijnen daarna. Wie het programma terugleest, ziet geen eigenaars en geen leningen meer, enkel adressen.

### Geen null: `Option` en `Result`

Een tweede idee uit Rust: er bestaat geen `null`.

- Wil een functie zeggen dat er **misschien** geen waarde is, dan geeft ze een **`Option`** terug: `Some(waarde)` of `None`.
- Kan een functie **mislukken**, dan geeft ze een **`Result`** terug: `Ok(resultaat)` of `Err(fout)`. Dat vervangt exceptions voor gewone fouten.

```rust
fn deel(a: i32, b: i32) -> Result<i32, String> {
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
}
```

Het zesde element van een lijst met twee elementen geeft `None`; delen door nul geeft `Err`. Met `match` behandel je elk geval, en de compiler controleert dat je er geen vergeet. De beruchte null pointer exception uit Java bestaat zo niet. Ook deze types verdwijnen bij het compileren: wat overblijft, zijn getallen in het geheugen die je zelf moet herkennen.

### Waarom Rust? Vergeleken met andere talen

Rust is de enige gangbare taal die **zo snel is als C** én **geheugenveilig**. Dat zie je als je de talen naast elkaar zet:

| Taal | Geheugenveilig? | Zonder garbage collector? | Typisch gebruikt voor |
|---|---|---|---|
| C / C++ | **nee** | ja | Besturingssystemen, browsers, games, embedded |
| Zig | veiliger dan C, maar **nee** | ja | Bun (tot 2026), de terminal Ghostty |
| Go | ja | **nee** | Cloud: Docker, Kubernetes |
| Java / C# | ja | **nee**, plus een runtime | Servers, Android-apps, bedrijfssoftware |
| **Rust** | **ja** | **ja** | Waar C en C++ zaten: kernels, browsers, tools |

Een garbage collector en een runtime zijn prima op een server, maar niet in een kernel of een stuurprogramma. Daar konden tot nu toe enkel C en C++ komen, en daar komt Rust nu ook.

Drie andere eigenschappen maken Rust aantrekkelijk. **Geen data races**: twee threads die tegelijk hetzelfde geheugen aanpassen, dat compileert niet, door dezelfde regel als bij borrowing (veel lezers of één schrijver). **Rust praat met C**: Rust roept C-code op, en omgekeerd, zodat je een programma stuk per stuk kan vervangen. En **Cargo**: één tool om te bouwen, te testen en bibliotheken te gebruiken. Daar staat een prijs tegenover: Rust heeft een **steile leercurve**, want de compiler weigert veel programma's die in een andere taal zouden werken, en compileren duurt lang.

### Waarom herschrijft iedereen naar Rust?

Vier redenen komen samen.

1. **Veiligheid.** Microsoft (2019) en het Chrome-team (2020) kwamen tot hetzelfde cijfer: ongeveer **70%** van de ernstige beveiligingslekken zijn geheugenfouten, zoals use-after-free of buiten een lijst schrijven. In Rust compileert zo'n lek niet.
2. **De overheid duwt.** Het Amerikaanse cyberagentschap CISA en de FBI vroegen makers van kritieke software in C of C++ om tegen **1 januari 2026** een plan te publiceren om geheugenfouten af te bouwen (*Product Security Bad Practices*). Het is niet bindend, maar wel een duidelijk signaal.
3. **Het kan stap voor stap.** Omdat Rust met C praat, vervang je één module en laat je de rest staan. Google merkte dat lekken vooral in **nieuwe** code zitten: oude code die al jaren draait, is grotendeels uitgekuist. Android schreef daarom nieuwe code in Rust en liet de oude staan. Het aandeel geheugenfouten in de lekken daalde van **76%** in 2019 naar **minder dan 20%** in 2025.
4. **AI maakt het goedkoop.** Een onderzoeksproject bij Microsoft mikt op "1 engineer, 1 month, 1 million lines": één ontwikkelaar die met AI-agents een miljoen regels omzet in een maand. Dat is een doel, geen resultaat, en Microsoft verduidelijkte dat Windows niet herschreven wordt. Bun werd in 2026 wel echt met Claude van Zig naar Rust omgezet (zie Trend 2).

**Maar:** geheugenveilig is niet hetzelfde als correct. Een rewrite moet al het gedrag van de oude versie behouden, ook de rare kantjes waar iemand op rekent. Controleren of dat lukt, is eigenlijk reverse engineering van je eigen software.

> **Case: wie herschrijft er al?** Firefox kreeg in 2017 een CSS-engine in Rust (Stylo). Android schrijft sinds 2021 nieuwe systeemcode in Rust. Linux 6.1 bevatte eind 2022 de eerste Rust-code in de kernel, en in december 2025 besloten de kernelontwikkelaars dat Rust "niet langer experimenteel" is. Windows kreeg in 2023 een deel van de kernel (GDI) in Rust. Ubuntu 25.10 verving `sudo` en basiscommando's door Rust-versies. Google meet dat Rust-code in Android per regel ongeveer **1000 keer minder** geheugenlekken bevat dan C en C++, en dat Rust-wijzigingen 4 keer minder vaak teruggedraaid worden. Maar het is niet altijd Rust: het TypeScript-team zette zijn compiler in 2025 over naar **Go**, omdat de bestaande code beter op Go leek en een garbage collector voor een compiler geen probleem is. Resultaat: ongeveer 10 keer sneller. Kies de taal die bij het probleem past.

Voor deze les telt vooral dit: een rewrite naar Rust levert machinecode op. Een programma dat vroeger in Java of C# geschreven was, wordt zo veel moeilijker om terug te lezen. Waarom precies, zie je in deel 3.

### Wat doet de compiler met je code?

De compiler **controleert** eerst de types en de regels van ownership. Dan **optimaliseert** hij: hij herschrijft je code zodat ze sneller en kleiner is. Op het einde blijft **machinecode** over. Onderweg gebeuren drie dingen die het terugvinden van je code moeilijk maken.

| | Wat gebeurt er? | Gevolg voor wie terugleest |
|---|---|---|
| **Kopiëren** | Een generieke functie (**generics**), zoals `grootste` voor getallen en letters, wordt een kopie per type. Eén koekjesvorm, veel koekjes | Drie functies in plaats van één |
| **Verdwijnen** | Een kleine functie wordt ingevuld waar je ze gebruikt: **inlining** | De functie zelf bestaat niet meer |
| **Toevoegen** | Controles die je niet schreef, zoals "valt deze index binnen de lijst?". Gaat het fout, dan stopt het programma met een **panic** | Code die nooit in je broncode stond |

Het gevolg: wat in het gecompileerde bestand zit, lijkt niet meer op wat je schreef. Meer code, een andere vorm, en geen namen van types.

### Namen eruit: `strip`

Een programma bevat vaak nog **symbolen**: naamkaartjes die zeggen op welk adres welke functie begint. De processor heeft ze niet nodig. Een debugger, een crashrapport en een reverse engineer wel: met de namen weet je meteen waar `bereken_korting` staat.

**Strippen** haalt die naamkaartjes weg. Vergelijk het met de naambordjes van alle deuren in een gebouw halen: de kamers blijven precies hetzelfde, maar je moet zelf uitzoeken wat waar is.

| Ons Rust-voorbeeld | Met namen | Gestript |
|---|---|---|
| `bereken_korting` te vinden? | ja | nee |
| Aantal symbolen | 881 | 72 |
| Machinecode (bytes) | 221.436 | 221.436 |

Strip verandert dus geen enkele instructie. Het programma doet exact hetzelfde, het is enkel moeilijker te lezen. Praktisch: Rust stript standaard **niet**, ook niet in een release-build. Dat zet je zelf aan met `strip = "symbols"` onder `[profile.release]` in `Cargo.toml`.

> **Case: strip vergeten, hoe Diablo terugkwam.** Diablo, de klassieker van Blizzard uit 1996, werd nooit als broncode vrijgegeven. Maar op de schijf van de Japanse PlayStation-versie uit 1998 stond per ongeluk een debugbestand met alle namen: van bestanden, functies, structuren en variabelen. Namen en types raden kost maanden; hier kon je ze opzoeken. In 2018 verscheen **Devilution**: broncode die, gecompileerd met de oude compiler, exact de originele Diablo oplevert. Daarop bouwde **DevilutionX**, dat Diablo vandaag laat draaien op Linux, macOS, telefoons en consoles. De les: één vergeten debugbestand of **source map** in je release maakt al je strippen ongedaan.

**Kernpunt.** De controles van Rust verdwijnen na het compileren. De compiler kopieert, vult in en voegt toe, `strip` haalt de namen weg. Wat overblijft, lijkt niet op je broncode, maar doet exact hetzelfde.

---

## Deel 2: Wat is reverse engineering?

### Definitie

**Reverse engineering** betekent: een afgewerkt product onderzoeken om te begrijpen **hoe het werkt**. Bij software heb je enkel het programma, niet de broncode.

Het wordt ook misbruikt: om licenties en kopieerbeveiliging te kraken, cheats te bouwen of producten na te maken. Hetzelfde gereedschap, een ander doel. En onthoud: **het doel is begrip**, niet de originele broncode terugkrijgen. Die krijg je bijna nooit terug.

### Waarom is reverse engineering nuttig?

Reverse engineering klinkt als iets van crackers, maar het meeste werk is legaal en nuttig.

| Doel | Wat betekent het? | Voorbeeld |
|---|---|---|
| **Beveiligen** | Malware begrijpen en stoppen; lekken vinden vóór een aanvaller | Een antivirusbedrijf dat nieuwe malware herkent |
| **Laten samenwerken** | Een gesloten formaat of protocol lezen | LibreOffice opent Word-bestanden; Linux praat met Windows dankzij Samba |
| **Bewaren** | Software laten leven als de maker stopt | Flash, oude games, oude bedrijfssoftware |
| **Herstellen** | Een fout verbeteren als de leverancier het niet doet | Mag in de EU voor wie het programma rechtmatig heeft |
| **Controleren** | Nagaan of software doet wat ze belooft | Welke gegevens verstuurt een app? Bedriegt een auto bij de uitlaattest? |
| **Leren** | Begrijpen hoe goede software gebouwd is | Je eigen release onderzoeken zoals een aanvaller |

Het voorbeeld bij herstellen is Belgisch. In 2021 besliste het Europees Hof van Justitie in *Top System tegen de Belgische Staat* dat wie een programma rechtmatig heeft, het mag decompileren om een fout te verbeteren. Selor, de overheidsdienst die examens organiseerde, had software van een leverancier gedecompileerd om fouten te herstellen.

Het is ook een beroep: malware-analisten, pentesters en beveiligingsonderzoekers doen dit elke dag, en veel bedrijven betalen **bug bounties** aan wie een lek vindt en het netjes meldt.

> **Case: drie keer reverse engineering voor het goede doel.**
>
> *WannaCry (mei 2017).* Ransomware versleutelde de bestanden van meer dan 200.000 computers in 150 landen, ook in Britse ziekenhuizen. De onderzoeker Marcus Hutchins zag in de code dat de malware een onbestaand webadres probeerde te bereiken. Hutchins registreerde dat adres voor ongeveer tien dollar. Als het antwoordde, stopte de malware: een noodrem, een *kill switch*. De verspreiding stopte.
>
> *Dieselgate (2015).* In 2014 maten onderzoekers van een Amerikaanse universiteit dat Volkswagen-diesels op de weg veel meer uitstootten dan in het labo. In 2015 gaf Volkswagen toe dat het de test bedroog, voor ongeveer elf miljoen auto's. Later lazen onderzoekers de software van de motorcomputer terug en vonden de code die herkent dat de auto op een testbank staat en dan schoner rijdt.
>
> *Samba (sinds 1992).* Andrew Tridgell wilde een Unix-computer bestanden laten delen met Windows. Er was geen documentatie, dus bekeek Tridgell het netwerkverkeer, pakket per pakket, en bouwde het na. Vandaag zit Samba in bijna elke NAS.
>
> Drie keer hetzelfde gereedschap als een cracker, maar met een ander doel: een aanval stoppen, een bedrijf controleren, en systemen laten samenwerken.

### Van bytes naar iets leesbaars

Hoe ga je van een programma naar iets wat een mens kan lezen? Lees de tabel van onder naar boven.

| Laag | Hoe ziet het eruit? | Gereedschap |
|---|---|---|
| Broncode | `if (klant->punten > 100)` | Wat de ontwikkelaar schreef |
| Pseudocode | `if (arg0[2] <= 100)` | **Decompiler**: een reconstructie, raadt namen en structuur |
| Assembly | `cmp w9, #100` | **Disassembler**: een vertaling van de bytes, één op één |
| Machinecode | `1f 91 01 71` | Wat de processor uitvoert |

Een **disassembler** vertaalt de bytes één op één naar **assembly**: leesbare instructies, zoals "vergelijk dit getal met honderd". Betrouwbaar, maar heel laag niveau: een kleine functie wordt tientallen regels. Een **decompiler** maakt er code van die op C lijkt: **pseudocode**. In de tweede rij is `klant` `arg0` geworden, en "groter dan 100" is omgedraaid tot "kleiner dan of gelijk aan 100", met de takken omgewisseld. Hetzelfde gedrag, een andere vorm.

Het belangrijkste verschil: **een disassembler vertaalt, een decompiler reconstrueert**. Een decompiler moet raden wat variabelen zijn en of iets een `if` of een lus was. Pseudocode is dus nooit de originele broncode.

### Lezen of laten draaien?

Er zijn twee manieren om een programma te onderzoeken, en elk heeft een blinde vlek.

**Statische analyse** is lezen: je bekijkt het bestand **zonder** het uit te voeren, met een disassembler of decompiler. Je ziet alles, ook code die zelden loopt, en het is veilig, ook bij malware. Maar je ziet niet wat **versleuteld** is, en ook niet de waarden die pas ontstaan tijdens het draaien, zoals wat een gebruiker intypt of wat een server terugstuurt. Een goede use case: een **verdachte bijlage** onderzoeken zonder ze te openen. Welke webadressen en bestandsnamen staan erin? In ons voorbeeld is lezen al genoeg: `AP-2026` staat leesbaar in het bestand.

**Dynamische analyse** is laten draaien: je voert het programma uit en kijkt mee, met een debugger (die het programma pauzeert zodat je in het geheugen kan kijken), een profiler (die toont waar de tijd naartoe gaat), logs of het netwerkverkeer. Je ziet echte waarden, ook wat het programma onderweg ontsleutelt. Maar je ziet enkel het pad dat nu loopt, en slimme malware merkt soms dat ze in een virtuele machine draait en houdt zich dan koest. Malware voer je enkel uit in een afgesloten virtuele machine. Een goede use case is GTA Online, verderop in dit deel: een profiler toonde tijdens het laden welke twee functies alle tijd opslokten. Door te lezen zie je de code, niet hoeveel tijd ze kost.

In de praktijk wissel je af: **lezen levert een vermoeden op, laten draaien toetst het**.

### Versleuteld op schijf, leesbaar in het geheugen

Stel dat je de kortingscode versleutelt. Wie het bestand leest, ziet dan enkel onzin, zoals `9f 3a c1 …`. Maar het programma moet de code van de klant ermee vergelijken, en moet ze daarvoor **ontsleutelen**. Daarvoor heeft het de **sleutel** nodig, die dus ook in het programma zit of door het programma berekend wordt. Op dat moment staat `AP-2026` gewoon in het geheugen. Met een debugger of een geheugendump (een kopie van alles wat op dat moment in het geheugen staat) lees je de tekst, en vaak vind je ook de sleutel.

Is versleutelen dan zinloos? Nee. Alles hangt af van de vraag **wie de sleutel heeft**.

- **Wél veilig: de aanvaller heeft de sleutel niet.** Een laptop met BitLocker of FileVault: de sleutel komt uit je wachtwoord of zit in een beveiligingschip. Een dief die de schijf uitbouwt, ziet enkel onzin. Je bestanden staan wel ontsleuteld in het geheugen terwijl je werkt, maar dan zit jij achter je eigen toestel. Hetzelfde geldt voor bestanden die je zelf versleutelt voor je ze in de cloud zet.
- **Niet veilig: de aanvaller draait het programma zelf.** Dan moet de sleutel mee in de app zitten: bij een kortingscode, een API-sleutel of kopieerbeveiliging. Wie de app draait, heeft de sleutel. Versleutelen maakt het werk moeilijker, maar je koopt enkel tijd.

Onthoud: **encryptie beschermt tegen wie de sleutel niet heeft, en wie het programma draait, heeft hem**. Het echte antwoord is ook hier: zet het geheim niet in de app, maar laat de server beslissen.

### De aanpak in vier stappen

1. **Verkennen.** Wat voor bestand is het: Windows, Mac, Android, Java? Welke teksten staan er leesbaar in? Welke bibliotheken gebruikt het? Dat kost minuten en levert vaak al veel op.
2. **Zoeken.** Je zoekt het stukje dat je interesseert door een spoor te volgen: een foutmelding, een tekst, een netwerkverzoek. Waar die gebruikt wordt, zit de code die je zoekt.
3. **Begrijpen.** Je leest dat stukje, geeft functies en variabelen een naam, en vormt een vermoeden.
4. **Toetsen.** Klopt het? Laat het programma draaien, verander iets en kijk wat er gebeurt.

In ons voorbeeld is stap één meteen raak: in het gecompileerde C-programma staat de tekst `AP-2026` gewoon leesbaar.

Een goede gewoonte: schrijf bij elke bewering of je ze **gezien**, **afgeleid** of **gegokt** hebt. Dat onderscheid komt terug bij AI-agents.

> **Case: GTA Online, zes minuten laden.** In februari 2021 laadde GTA Online al jaren ongeveer zes minuten. Een speler doorliep de vier stappen, zonder broncode. *Verkennen*: één processorkern stond op 100%, de game was dus aan het rekenen. *Zoeken*: een **profiler**, die toont waar een programma zijn tijd verliest, wees twee functies aan. *Begrijpen*: de game laadde zo'n 63.000 items uit 10 MB tekst, liep bij elk item opnieuw door de hele resterende tekst, en vergeleek elk item met alle vorige: kwadratisch werk. *Toetsen*: met een snelle versie van beide functies zakte de laadtijd naar 1 minuut 50 seconden. Rockstar betaalde 10.000 dollar en repareerde het zelf.

**Kernpunt.** Reverse engineering dient om te begrijpen, meestal voor legale doelen. Een disassembler vertaalt, een decompiler reconstrueert. Lezen levert een vermoeden op, laten draaien toetst het.

---

## Deel 3: Waarom is het moeilijk?

### Compileren is informatie weggooien

Dit is de kern van het hele onderwerp.

| Verdwijnt | Blijft |
|---|---|
| Namen van variabelen en functies | Het **gedrag**: het programma doet nog altijd hetzelfde |
| Types en structuren | Getallen, zoals 100, 10 en 25 |
| Commentaar | Teksten, tenzij iemand ze bewust verbergt |
| Vaak zelfs waar een functie begint en eindigt | Aanroepen naar het besturingssysteem: een bestand openen, een netwerkverbinding maken |
| Alle abstracties waarmee jij nadacht: klassen, generics, ownership | |

Vergelijk het met een taart. Je kan proeven wat erin zit en een recept schrijven dat dezelfde taart oplevert. Maar de notities in de kantlijn van het originele recept krijg je nooit terug.

Er bestaan oneindig veel broncodes die hetzelfde gedrag geven. Daarom vindt een decompiler **een** programma dat hetzelfde doet, nooit **het** programma dat jij schreef.

> **Case: Super Mario 64, byte per byte terug.** In één bijzonder geval kom je toch bijna bij *het* programma: met *matching decompilation*. Fans schrijven C-code voor één functie uit de game, compileren die met de originele compiler uit 1996 en dezelfde instellingen, en vergelijken: zijn de bytes exact gelijk? Zo ja, volgende functie. Zo nee, herschrijven. De compiler is de scheidsrechter, duizenden functies lang. Het lukte omdat Nintendo de eerste versies zonder optimalisatie had gecompileerd. Het resultaat geeft exact dezelfde game, maar de namen en het commentaar zijn verzonnen: het gedrag is gelijk, de gedachten van de ontwikkelaars niet. In mei 2020 liet Nintendo de pc-versie die eruit voortkwam offline halen; de broncode, die je eigen exemplaar van de game nodig heeft, bleef online. Deze aanpak komt terug bij AI-agents.

### De ladder: van bijna open naar heel moeilijk

Niet elke taal is even moeilijk terug te lezen. Deze ladder helpt je redeneren.

| Niveau | Voorbeelden | Waarom? |
|---|---|---|
| 1. Bijna open | Python, Java, Kotlin, C#, gewone JavaScript | Bytecode met namen en types, of gewoon broncode |
| 2. Namen weg | Geminificeerde JavaScript, Android-apps | De namen zijn vervangen door `a`, `b` en `c`; structuur en teksten blijven |
| 3. Tussenin | Go, Swift, Unity-games, WebAssembly | Machinecode, maar de runtime bewaart namen, bijvoorbeeld voor foutmeldingen |
| 4. Moeilijk | C en C++, gestript | Weinig informatie, wel goede tools |
| 5. Heel moeilijk | Rust, gestript | Kopieën, inlining en extra controles |
| 6. Extreem | Bewust verborgen code (Denuvo, VMProtect) | Omgezet naar een eigen, geheime instructieset |

De les van de ladder: **het gaat niet om de taal, maar om wat je levert**. Bytecode met namen, of kale machinecode?

> **Case: Minecraft, verborgen namen en een ommekeer.** Minecraft Java Edition werd vanaf 2009 geleverd met namen als `a`, `b` en `c`. Maar Java-bytecode bewaart structuur, types en teksten, dus de community raadde de namen zelf, bij elke update opnieuw. In 2019 publiceerde Mojang de echte namen onder een beperkte licentie, en sinds december 2025 zijn ze niet meer verborgen: het verbergen kostte meer dan het opbracht. Let op: **leesbaar is niet hetzelfde als open source**. Je mag de code lezen, maar niet zomaar kopiëren.

### Waarom Rust zo moeilijk is, en wat het toch verraadt

Waarom staat gestripte Rust zo hoog op de ladder? Kijk naar de getallen uit onze eigen proef. De kortingsfunctie in C is **180 bytes** machinecode. Hetzelfde programma in Rust is **221.436 bytes**: meer dan 1.200 keer zoveel.

Waarom zo veel?

- Rust stopt alles in **één groot bestand**, ook de standaardbibliotheek.
- De compiler maakt **kopieën** en **vult functies in**, zoals je in deel 1 zag.
- Hij voegt **controles** toe die je nooit schreef.
- Teksten worden soms **in stukjes** vergeleken, waardoor je `AP-2026` niet meer als geheel terugvindt.

Je zoekt een naald in een hooiberg, en de naald is in stukken geknipt.

Maar Rust verraadt ook dingen: de **foutmeldingen van panics**, met de namen van bronbestanden; de namen van de gebruikte **bibliotheken** (*crates*); de **versie van de compiler**; en herkenbare stukken van de standaardbibliotheek. Microsoft gebruikt dat om malware in Rust te analyseren: ze bouwen dezelfde bibliotheken zelf, herkennen ze in het bestand en strepen ze weg. Wat overblijft, is de eigen code van de maker.

**Kernpunt.** Compileren gooit namen, types en structuur weg, maar het gedrag blijft. Hoe moeilijk terugvinden is, hangt af van wat je levert: bytecode met namen is bijna open, gestripte Rust heel moeilijk, maar niet onmogelijk.

---

## Deel 4: Kan je je software beschermen?

### Eerst: tegen wie verdedig je?

Voor je iets beschermt, vraag je: tegen wie? Dat heet een **threat model**.

| Aanvaller | Wat heeft die? |
|---|---|
| Een **nieuwsgierige** gebruiker | Een gratis tool en een uur tijd. Geeft het daarna op |
| Een **concurrent** of **cracker** | Dagen tijd, ervaring en goede tools |
| Een **gemotiveerd team** | Maanden tijd, geld, en tegenwoordig ook AI |

Tegen de eerste helpt bijna alles, tegen de laatste niets volledig. Het realistische doel is dus **de kosten verhogen en tijd winnen**, niet "onmogelijk maken".

### Wat kan je doen?

Van goedkoop naar duur:

| Techniek | Wat doet het? | Helpt tegen | Prijs |
|---|---|---|---|
| **Strippen**, minificeren | Namen weghalen | Snel meelezen | Bijna niets: altijd doen |
| **Native compileren** | Machinecode in plaats van bytecode (C# met NativeAOT): van niveau één naar vier op de ladder | Bytecode-decompilers | Grotere bestanden |
| **Teksten versleutelen** | `AP-2026` pas ontsleutelen als het programma het nodig heeft | Zoeken naar teksten | Niet tegen een debugger |
| **Obfuscation** | Code bewust onleesbaar maken met hetzelfde gedrag, bijvoorbeeld alles in één grote lus die van stukje naar stukje springt | Begrijpen | Trager, moeilijker te debuggen |
| **Virtualisatie** | Code omzetten naar een eigen, geheime instructieset, met een interpreter in je programma | Bijna alle tools | Veel trager (Denuvo) |

Het gemeenschappelijke idee: **het gedrag blijft**, want het programma moet nog werken. Enkel het lezen wordt duurder.

> **Case: Denuvo, wat koopt kopieerbeveiliging?** Denuvo is de bekendste kopieerbeveiliging voor pc-games, met virtualisatie, en ze wordt toch altijd gekraakt. De econoom Volckmann schatte de omzet van 86 games op Steam via reviews en spelersaantallen. Wordt Denuvo meteen gekraakt, dan verliest een game ongeveer **20%** van zijn omzet. Houdt het **twaalf weken** stand, dan is er bijna geen verlies meer: wie wilde betalen, heeft dan al gekocht. (De studie zit achter een betaalmuur; de cijfers komen uit de samenvatting en de pers.) En er is een prijs: bij *Resident Evil Village* (2021) haperde de beschermde versie, de gekraakte niet. Dit is een threat model met cijfers: je koopt tijd, en je weet hoeveel die waard is.

### Anti-debugging: de app kijkt terug

Een programma kan ook terugkijken naar wie er meekijkt. Bij **anti-debugging** controleert de app of er een debugger aan hangt: ze vraagt het aan het besturingssysteem (op Windows bestaat daar `IsDebuggerPresent` voor), of ze meet of de code verdacht traag loopt. Een **integriteitscontrole** berekent een controlegetal (checksum) van de eigen code: heeft iemand iets weggepatcht, dan klopt het niet meer. Veel bankapps controleren ook of ze op een geroote telefoon of in een emulator draaien.

Elke controle op het toestel is zelf code, en code kan je lezen en aanpassen: je patcht de controle weg, of je laat ze met Frida altijd "nee" antwoorden. Sterker is **attestatie** met Play Integrity (Android) of App Attest (iOS): Google of Apple tekent een verklaring dat het om de echte app op een echt toestel gaat, en je **server** controleert die verklaring. Dat is veel moeilijker te vervalsen, maar niet onmogelijk. De keerzijde van anti-debugging: echte gebruikers met een geroote telefoon worden ook geweigerd, en malware gebruikt dezelfde trucs om analisten te ontwijken.

### Het fundamentele probleem

Waarom lukt bescherming nooit volledig? Omdat **de processor de code moet kunnen uitvoeren**, en wat de processor kan lezen, kan de eigenaar van de computer ook lezen. Daarbovenop is het oneerlijk verdeeld:

| Verdediger | Aanvaller |
|---|---|
| Moet **alles** beschermen | Heeft **één gat** nodig |
| Moet het goed doen **vóór** de release | Heeft daarna onbeperkt tijd |
| Mag de gebruiker niet storen | Mag traag en omslachtig werken |
| De controles maken **elke** start trager, bij elke gebruiker | Kraakt **één keer**, daarna gebruikt **iedereen** de crack |

En wiskundig bewezen onderzoekers (Barak e.a.) in 2001 dat **perfecte obfuscation in het algemeen niet kan bestaan**. Niet alles is dus makkelijk te kraken, maar er bestaat geen methode die elk programma perfect verbergt.

> **Case: never trust the client.** In *The Division* (2016) meldde de game op je pc zelf zijn positie en gezondheid aan de server, en de server geloofde dat: cheaters teleporteerden en werden onsterfelijk. In 2002 bouwden fans een eigen Battle.net-server na, *bnetd*, die "okay" antwoordde op elke licentiecode, en de game geloofde het. *Valorant* (2020) draait het om: de server stuurt geen posities van vijanden die je niet kan zien, dus een cheat die door muren kijkt, heeft niets te lezen. De les: **wat de client weet, weet de cheater. Wat de client beslist, beslist de cheater.**

### Wat doe je in de praktijk?

In deze volgorde:

1. **Geen geheimen in de app**: geen API-sleutels, geen wachtwoorden, geen kortingscodes. Alles wat je levert, kan gelezen worden.
2. **Beslis op de server**: prijzen, rechten en licenties controleer je daar.
3. **Strip je releases** en lever geen debugbestanden of source maps mee. Denk aan Diablo.
4. **Maak alles herroepbaar**. Lekt er toch een sleutel, dan moet je die kunnen intrekken: korte tokens, een sleutel per gebruiker.
5. Pas dan **obfuscation**, enkel op het kleine deel dat het waard is, en meet wat het kost.

Voor ons voorbeeld betekent dat: de kortingscode hoort niet *beter verstopt* te worden. Ze hoort **niet in de app**. De app stuurt de code naar de server, en de server beslist.

**Kernpunt.** Bescherming koopt tijd, geen veiligheid. Enkel wat je niet levert, is echt veilig.

---

## Praktijk: web- en mobiele apps

De meeste ontwikkelaars bouwen geen games in C, maar webapps en mobiele apps. Net daar is reverse engineering het makkelijkst.

### Een webapp: je levert de broncode mee

De **DevTools** van je browser (F12) zijn de handigste reverse-engineeringtool die er bestaat. In *Sources* staat al je JavaScript. Geminificeerde code maak je met één klik weer leesbaar. In *Network* zie je elke API-aanroep met adressen, parameters en tokens, en in *Application* de cookies en localStorage. Minificeren maakt namen korter, maar de logica en de teksten blijven: niveau 2 op de ladder.

```text
// main.4f2a9c.js, zoals de browser het krijgt
function k(e,t){let n=0;e.p>100&&(n+=10);
t==="AP-2026"&&(n+=25);return n}
```

Een **source map** koppelt geminificeerde code terug aan je originele bestanden. Staat ze online, dan ziet iedereen je originele broncode, met namen en commentaar. Create React App maakte source maps standaard mee aan in productie; Vite en Next.js doen dat standaard niet. Controleer wat je build doet en wat er echt op je server staat.

### Een mobiele app: een zip-bestand vol code

Een Android-app (APK) en een iPhone-app (IPA) zijn zip-bestanden. Wat je erin vindt, hangt af van hoe de app gebouwd is:

| Gebouwd met | Wat zit er in de app? | Hoe leesbaar? |
|---|---|---|
| Kotlin / Java (Android) | `classes.dex`: bytecode | Niveau 1: een decompiler (JADX) maakt er bijna de broncode van. Niveau 2 met R8: de namen worden `a`, `b`, `c` |
| React Native | Een JavaScript-bundel, tegenwoordig vaak als Hermes-bytecode | Niveau 2: de logica en de teksten blijven |
| Flutter | `libapp.so`: Dart, gecompileerd naar machinecode | Niveau 3 à 4: moeilijker, maar de teksten blijven leesbaar |
| Swift (iOS) | Machinecode, door de App Store versleuteld | Niveau 3: op een gejailbreakt toestel te ontsleutelen, en Swift bewaart veel namen |

**JADX** is een gratis decompiler voor Android-apps: je opent de APK en leest bijna de originele Java-code. **R8** is de optimizer die Android bij een release-build gebruikt. Hij gooit ongebruikte code weg en vervangt de namen van klassen en methodes door `a`, `b` en `c`, zoals minificeren bij JavaScript. De structuur en de teksten blijven, dus de app is nog altijd leesbaar, alleen trager te begrijpen.

Bij elke app zitten ook een manifest (`AndroidManifest.xml` of `Info.plist`) met de rechten en vaak de adressen van servers, en alle resources: teksten, afbeeldingen en configuratiebestanden.

### Je API is publiek, ook als je ze niet documenteert

Met een proxy zoals **mitmproxy** of **HTTP Toolkit** zie je elk verzoek dat een app naar de server stuurt, en elk antwoord. De server kan niet zien of een verzoek van jouw app komt: elk verzoek kan ook met de hand gemaakt worden. Vraagt de app `GET /api/bestellingen/1042` op en krijg je met hetzelfde token ook bestelling 1043 van iemand anders te zien, dan controleert de server niet *van wie* het object is. Dat heet **Broken Object Level Authorization**, nummer 1 in de OWASP API Security Top 10 (2023). **Certificate pinning** (de app vertrouwt enkel het certificaat van jouw server) maakt meekijken moeilijker, maar met Frida zet je het uit. Het is opnieuw *never trust the client*: de server controleert elk verzoek zelf.

> **Case: sleutels in apps.** Cybernews pakte eind 2024 156.080 iOS-apps uit: in **71%** stond minstens één geheim in de code. De meeste waren onschuldig, maar er zaten ook 19 geheime Stripe-sleutels tussen, en 2.218 slecht beveiligde Firebase-databanken met samen 19,8 miljoen records. Symantec vond in 2022 AWS-sleutels in **1.859** apps, waarvan 77% nog werkte. Vijf bankapps deelden dezelfde bibliotheek, waardoor meer dan 300.000 digitale vingerafdrukken bereikbaar waren. Geen geavanceerd reverse engineering: de app uitpakken en naar teksten zoeken volstond.

**Wat doe je als ontwikkelaar?** Zet geen geheime sleutels in de app; publieke sleutels mogen, als de regels op de server kloppen. Heb je een geheime sleutel nodig, laat dan je eigen server de aanroep doen. Zet geen source maps online en zet R8 aan op Android, zodat de namen kort en nietszeggend worden. Lekt er toch een sleutel, trek hem dan in: de oude versie van je app staat nog op duizenden telefoons.

---

## Praktijk: GTA VI, een console-exclusive op pc?

Op 19 november 2026 verscheen *Grand Theft Auto VI*, enkel voor PlayStation 5 en Xbox Series. Volgens Take-Two bracht de game op de eerste dag 3,79 miljard dollar op. Een pc-versie is niet aangekondigd. Binnen twee weken lekte een Xbox-versie, probeerden fans met AI-agents ze op pc te laten draaien, en haalde Take-Two bijna 14.000 projecten van GitHub. Veel beweringen zijn door niemand gecontroleerd, daarom staat telkens wie iets beweert.

> **Case: twee weken in november.**
>
> | Datum | Wat gebeurde er? |
> |---|---|
> | 19/11 | Release. Een lekker die zich "Cyberleek" noemt, zet een Xbox-versie van 209 GB online, eerst zonder het hoofdprogramma |
> | 21/11 | Project *Leonida* op GitHub, gestart door een scholier (vijftien, volgens eigen zeggen). Discord: bijna 180.000 leden |
> | 23/11 | Ook het hoofdprogramma lekt |
> | 24/11 | Eerste verzoek van Take-Two aan GitHub om Leonida en 3.007 kopieën te verwijderen. De projectleider schrijft: "I quit guys. I'm sorry." |
> | 1–3/12 | Nog 21 verzoeken, samen ongeveer 10.900 projecten, ook de opvolgers van Leonida |
>
> Samen 22 verzoeken en ongeveer 13.900 projecten, vooral *forks*: kopieën die mensen met één klik maken. Hoe de lekker aan de Xbox-versie kwam, weet niemand. Xbox-games zijn versleuteld en er is geen bekende manier om ze van een console te halen, dus het lek kwam waarschijnlijk van binnenuit.

### Waarom kon het zo snel, en waarom lukt het toch niet?

Een PlayStation 3-game naar pc brengen is jaren werk: die console had een heel andere processor, dus moest elke instructie vertaald worden. De Xbox Series heeft dezelfde soort processor als je laptop (x86-64), dus de code van de game kan gewoon draaien. Wat moet er dan nog gebeuren?

1. De game roept **functies van de Xbox** op, voor geheugen, bestanden en de controller. Die bestaan niet op Windows, dus moet je ze nabootsen, zoals Wine dat met Windows doet op Linux.
2. De **code voor de grafische kaart**, 26.503 kleine programma's, is voorgecompileerd voor de chip van de console. Die moet je vertalen.

Sommige fouten zie je enkel door te spelen. In één project zonken de boten: de golven werden op de grafische kaart berekend, maar de natuurkunde van de game kreeg die gegevens nooit te zien. En Leonida meldde trots dat alle vertaalde grafische code door de controle kwam. Maar die controle kijkt of de code **geldig** is, niet of ze **hetzelfde doet**. Geldig is niet hetzelfde als juist.

> **Case: hoe ver kwamen ze? Wie zegt wat?** Leonida toonde de openingsbeelden en daarna een zwart scherm. Een ander project heeft een commit met de boodschap "Run GTA VI from first boot into the world", maar een commitbericht is een bewering, geen bewijs. Een derde claimt 26 tot 30 beelden per seconde, met framegeneratie, waarbij de grafische kaart een deel van de beelden gokt. Het eerlijkste project schrijft: "Full-game startup is unverified". Al die cijfers komen van de makers zelf; niemand heeft ze nagemeten. Een opvolger van Leonida schrijft dat de code gemaakt wordt door "automated workers under a lead"; een analyse telde 9.404 pull requests in 71 uur, ook dat niet gecontroleerd. En de keerzijde van de hype: een virale video bleek GTA V, en nep-projecten die een pc-versie beloofden, installeerden een programma dat wachtwoorden steelt.

Drie vragen bij elke bewering: **wie zegt dit, over welk bestand, en hoe controleer ik het?** En voer nooit zomaar code uit omdat ze belooft wat je graag wil.

### Take-Two slaat terug

Volgens Take-Two zouden de projecten de gelekte bestanden "decompile, translate, and recompile [...] into an unauthorized, functioning PC build [...] prior to Take-Two's commercial release". Dat laatste is opvallend: officieel is er geen pc-versie aangekondigd. GitHub vond geen bewijs dat de projecten een beveiliging kraakten, maar verwijderde ze toch op grond van auteursrecht: ze bouwden verder op gestolen bestanden. Wat leer je hieruit?

- **Bescherming**: de versleuteling van de Xbox werd niet gekraakt. Het lek kwam eromheen.
- **Techniek**: dezelfde processor is het makkelijke deel, het werk zit in de rest. Geldig is niet hetzelfde als juist.
- **Recht**: reverse engineering mag in Europa soms, maar enkel voor wie het programma **rechtmatig** heeft. Een gelekte versie valt daarbuiten. Projecten die werken met een game die je zelf gekocht hebt, staan nog online.

---

## Deel 5: Het gereedschap

### Welke tool voor welk bestand?

Je hoeft geen tools van buiten te kennen. Wel het idee: **voor elk soort bestand bestaat er ander gereedschap**.

| Wat heb je? | Tool (voorbeelden) | Wat krijg je? |
|---|---|---|
| Java- of Android-app | JADX, CFR | Bijna de originele Java-code |
| C#-programma | ILSpy, dnSpy | Bijna de originele C#-code |
| Programma in C, C++ of Rust | Ghidra (gratis, van de NSA), IDA, Hopper | Assembly en pseudocode |
| Een draaiend programma | Debugger, Frida | Echte waarden, tijdens het draaien |
| Netwerkverkeer | Wireshark | Wat het programma verstuurt |
| Twee versies | BinDiff | Wat er veranderd is |

Met **Frida** onderschep je functies in een draaiend programma. De ladder weerspiegelt zich hier: **hoe hoger de taal op de ladder, hoe minder de tool je kan teruggeven**.

### Voor machinecode: de grote namen

Voor machinecode zijn er vijf namen die je zal tegenkomen.

| Tool | Van wie? | Prijs | Waarom kies je het? |
|---|---|---|---|
| **IDA Pro** | Hex-Rays, **Luik** (sinds de jaren negentig) | 1.099 tot 8.599 euro per jaar | De industriestandaard, de beste decompiler |
| **Ghidra** | De NSA, open source sinds 2019 | Gratis | Bijna even goed, ook voor teams |
| **Binary Ninja** | Vector 35 (2016) | Een paar honderd dollar | Modern, makkelijk uit te breiden met scripts |
| **Hopper** | Klein bedrijf, macOS en Linux | Ongeveer 100 dollar | Goedkoop en eenvoudig; gebruikt voor deze les |
| **radare2** / Cutter | Open-sourcegemeenschap (sinds 2006) | Gratis | Commandoregel, scriptbaar; Cutter is de grafische schil |

De bekendste, IDA, is dus Belgisch, en wordt wereldwijd gebruikt door inlichtingendiensten, antivirusbedrijven en beveiligingsonderzoekers.

Het belangrijkste: **ze doen allemaal hetzelfde**. Ze zetten machinecode om naar assembly en daarna naar pseudocode, en tonen een lijst van functies, de teksten in het programma, en wie wat oproept. De verschillen zitten in de kwaliteit van de decompiler, het aantal ondersteunde processors en de prijs.

### Ghidra: de reverse-engineeringtool van de NSA

De NSA, de Amerikaanse inlichtingendienst, bouwde Ghidra vanaf het begin van de jaren 2000 voor eigen gebruik: om malware en buitenlandse software te analyseren. In maart 2017 lekte het bestaan uit via WikiLeaks, in de documenten over de CIA die *Vault 7* heten. In maart 2019 gaf de NSA Ghidra gratis weg op de RSA Conference, een maand later volgde de broncode op GitHub (Apache 2.0). In 2026 zit het aan versie 12, en sinds 2025 kan een AI-agent Ghidra bedienen via MCP, met een uitbreiding als GhidraMCP.

Waarom geeft een geheime dienst zijn gereedschap weg? Volgens de NSA: meer mensen die malware kunnen analyseren, een gemeenschap die de tool verbetert, en studenten die ermee leren en misschien later bij de NSA komen werken.

Zit er een achterdeur in? Eén dag na de release vond een onderzoeker dat Ghidra in de debugmodus een netwerkpoort openzette. Dat was een fout, geen achterdeur, en ze werd snel opgelost. Ze werd gevonden omdat iedereen de software kon onderzoeken: **open source maakt een tool niet vanzelf veilig, wel controleerbaar.**

### Zo ziet het eruit: ons voorbeeld in Ghidra

Open je ons gestripte kortingsprogramma in Ghidra, dan zie je drie vensters. Links de functies: Ghidra verzint namen op basis van het adres, zoals `FUN_100003e8c`. Enkel functies uit de standaardbibliotheek, zoals `strcmp` en `printf`, houden hun naam, want het besturingssysteem moet ze kunnen vinden. In het midden de assembly. Rechts de decompiler, vereenvoudigd:

```text
int FUN_100003e8c(long param_1, char *param_2)
{
  int iVar1 = 0;
  if (100 < *(int *)(param_1 + 8))
    iVar1 = 10;
  if (_strcmp(param_2, "AP-2026") == 0)
    iVar1 = iVar1 + 0x19;
  return iVar1;
}
```

Kijk wat er **weg** is: de functie heet niet meer `bereken_korting`, de klant heet `param_1`, en het veld `punten` is gewoon het geheugen acht bytes verder (`param_1 + 8`). En 25 staat er als `0x19`, hexadecimaal.

Kijk vooral wat er **gebleven** is: de logica. Meer dan 100 punten geeft 10, de juiste code geeft 25. En de geheime code staat er gewoon, leesbaar. Daarom hoort zo'n geheim niet in de app.

Daarna geeft een analist de functies en variabelen stap voor stap zelf namen. Dat is het eigenlijke werk, en precies daar helpt AI tegenwoordig.

**Kernpunt.** Kies het gereedschap volgens het soort bestand. Wat een tool teruggeeft, hangt af van wat er nog in het bestand staat.

---

## Praktijk: Adobe-software die blijft leven

Wat gebeurt er als een fabrikant met software stopt? Volgens de Video Game History Foundation is 87% van de klassieke games die in de VS verschenen niet meer te koop. Als de maker het niet bewaart, blijft er één weg over: reverse engineering. Flash en Photoshop tonen hoe dat gaat.

> **Case: Flash, van lekkenparadijs naar Rust.** Flash was jarenlang overal, en ook een van de grootste beveiligingsproblemen van het web. Toen in 2015 de tools van een Italiaans bedrijf dat spionagesoftware verkocht uitlekten, zaten er drie onbekende lekken in Flash bij, alle drie geheugenfouten: precies het soort fout dat de Rust-compiler weigert. Adobe stopte op 31 december 2020 met Flash Player, en op 12 januari 2021 blokkeerde Flash Player zichzelf. Vrijwilligers bouwden **Ruffle**: Flash Player opnieuw geschreven in **Rust**, die via **WebAssembly** in elke browser draait. Het Internet Archive gebruikt het, en in november 2026 zette itch.io meer dan 2.500 Flash-games weer online. Ruffle bouwt intussen 82% van de Flash-functies na (in 2023: 25%).

> **Case: hoe bouw je Flash na zonder erin te kijken?** Ruffle schrijft een klein Flash-testprogramma dat iets doet en tekst uitschrijft, voert het uit in de echte Flash Player en bewaart de uitvoer. Dan voeren ze hetzelfde uit in Ruffle. Exact gelijk? Dan klopt het. Zo niet, dan is er een fout of een rare eigenschap van Flash gevonden. Meer dan 4.500 zulke tests draaien bij elke wijziging. De belangrijkste regel: "It is strictly forbidden to decompile Flash Player". Ze kijken enkel naar wat Flash **doet**, nooit naar hoe het vanbinnen werkt: black-box reverse engineering. Echte games zijn de strengste test: één gemist detail gaf een zwart scherm in een typespel of te dikke lijnen in *Club Penguin*.

> **Case: Photoshop op Linux, zonder Windows te decompileren.** **Wine** bootst Windows na op Linux, maar de installer van Photoshop is gebouwd met de webbrowser-engine van Windows, Internet Explorer, en die bootste Wine net niet goed genoeg na. In januari 2026 repareerde een ontwikkelaar die kleine verschillen, en sindsdien installeert Photoshop onder Linux. Wine heeft een harde regel: Windows niet disassembleren en geen gelekte broncode gebruiken. Je schrijft testprogramma's die meten wat echt Windows doet, en Wine moet hetzelfde doen. De reviewer: "If tests pass on Windows reliably, it means the behavior is correct." Het is de methode van Ruffle: **het origineel is de scheidsrechter**.

---

## Trend 1: AI-agents als reverse engineers

Al het gereedschap uit deel 5 vroeg tot voor kort een ervaren mens met jaren oefening. Nu bedienen AI-agents dat gereedschap. Een taalmodel is goed in wat een klassieke decompiler niet kan: **betekenis geven**, namen raden, uitleggen wat een functie doet. Maar hoe goed zijn ze echt?

### Hoe goed zijn AI-agents?

Twee studies uit het najaar van 2026 geven een antwoord.

In *Humans vs. Machines* (oktober 2026) kregen negen AI-modellen dezelfde opgaven als 48 menselijke analisten. De drie sterkste modellen scoorden even goed als de tien beste mensen, in ongeveer tien minuten in plaats van meer dan een uur. Zwakkere modellen scoorden bijna niets. Opvallend: mensen keren voortdurend terug naar code die ze al zagen, agents verzamelen vooral nieuwe code en herlezen zelden.

*CyberBinGym* (november 2026) gaf agents honderd echte beveiligingslekken in programma's zonder broncode. De beste agent vond het lek in **88%** van de gevallen. Maar er iets mee doen dat echt werkt, een **exploit**, lukte maar in **20%**.

De les: **begrijpen lukt veel vaker dan correct doen**. Een agent geeft een plausibele uitleg, maar plausibel is niet hetzelfde als juist. Wat een agent zegt, moet je controleren.

### Patches verraden lekken: update snel

Een update die een lek repareert, is ook een aanwijzing. Een aanvaller vergelijkt de oude en de nieuwe versie (**patch diffing**, bijvoorbeeld met BinDiff) en ziet welke functies veranderd zijn. Vaak is dat één nieuwe controle, en die wijst precies aan waar het lek zat. Iedereen die nog niet geüpdatet heeft, is vanaf dan een doelwit. Vroeger vroeg dat een ervaren analist, en toch bestond al lang het gezegde *Patch Tuesday, Exploit Wednesday*. Nu doen agents het: in CyberBinGym (2026) vond de beste agent het lek in 88% van de echte patches, en bouwde in 20% een werkende aanval. **Als gebruiker: update snel. Als ontwikkelaar: zorg dat je updates snel en automatisch bij je gebruikers komen.**

### Post-quantum: vandaag versleuteld, morgen gelezen

Bijna alle versleutelde verbindingen gebruiken **RSA** of **elliptische curves** om sleutels uit te wisselen en handtekeningen te zetten. Een grote **quantumcomputer** kan die wiskunde breken. Zo'n computer bestaat, voor zover bekend, nog niet. Toch is het nu al een probleem, door **harvest now, decrypt later**: een aanvaller slaat vandaag versleuteld verkeer op en leest het later. Medische gegevens of staatsgeheimen moeten over tien jaar nog geheim zijn. Symmetrische encryptie zoals AES-256 blijft wel veilig.

De oplossing heet **post-quantum cryptografie**. NIST publiceerde in 2024 nieuwe standaarden: **ML-KEM** (FIPS 203) om sleutels uit te wisselen en **ML-DSA** (FIPS 204) voor handtekeningen. In TLS gebruikt men ze **hybride**: de klassieke methode (X25519) en ML-KEM samen. Breekt er één, dan houdt de andere stand. Chrome, Cloudflare en rustls doen dat al standaard.

Op **2 december 2026** vroeg de Amerikaanse NSA om de overstap **onmiddellijk** te versnellen. De aanleiding: grote AI-bedrijven hadden de overheid ingelicht over "ontdekkingen" die "sommige cryptografie" raken. Welke, werd niet gezegd. Volgens een gezamenlijke verklaring van NSA, CISA en het Witte Huis vormen die ontdekkingen "geen onmiddellijke en wijdverspreide dreiging", en experts lezen het nieuws heel verschillend. Europa had al een plan: elke lidstaat begint tegen eind 2026, kritieke infrastructuur moet tegen eind 2030 over zijn.

De les is **crypto-agility**: weet welke cryptografie je software gebruikt, en zorg dat je ze met een gewone update kan vervangen. Net als bij patches is wie snel kan updaten in het voordeel.

> **Case: Rust en post-quantum.** rustls kiest sinds mei 2025 standaard voor post-quantum sleuteluitwisseling, cargo sinds versie 1.89 (augustus 2025, behalve op Windows). Na het NSA-advies verscheen op 3 december rustls 0.23.48, die altijd post-quantum kiest als de andere kant het ondersteunt, en op 4 december volgde crates.io. Maar er was een valkuil: veel crates zetten `default-features = false`, waardoor de feature `prefer-post-quantum` stil wegviel. En de populaire crate `ring` ondersteunt geen post-quantum; de Rust Foundation raadt aan over te stappen. Of je geraakt bent, zie je in je eigen project met `cargo tree -i ring`. Heb je enkel een binary, dan helpt wat je in deel 3 zag: Rust verraadt de namen en versies van zijn crates, dus `strings app | grep -o 'ring-0\.[0-9.]*'` vindt ze terug. Wat een aanvaller helpt om je programma te begrijpen, helpt jou ook om het te controleren.

### REA: gereedschap voor agents

**REA** (*Reverse Engineer Anything*) is een open-sourceproject (MIT) uit april 2026 dat reverse-engineeringtools beschikbaar maakt voor AI-agents. Zo werkt het:

1. **Jij** stelt een vraag, bijvoorbeeld: "Waar staat de kortingscode in dit programma?"
2. De **AI-agent** leest de **skill**: een map met instructies in Markdown die zegt welke tool bij welk bestand hoort en hoe je iets bewijst.
3. **REA** geeft de tools aan de agent via **MCP**, het protocol waarmee een agent tools ontdekt en oproept. Je kent MCP uit de les over GraphQL.
4. De **bestaande tools** doen het echte werk: Ghidra, Hopper, IDA, JADX.

Hou de twee onderdelen uit elkaar: de skill zijn instructies en voert zelf niets uit, de MCP-server bevat de tools. En het grootste misverstand: **REA decompileert zelf niets**. Het is een laag tussen de agent en het bestaande gereedschap. Het project is razend populair op GitHub, maar populariteit meet aandacht, geen kwaliteit.

### Controleerbaar is niet hetzelfde als juist

Kan je de agent dan vertrouwen? REA probeert dat op te lossen met wat het **evidence** noemt. Elk resultaat zegt erbij:

- over **welk bestand** het gaat, exact, met een hash;
- **wie** het zegt: welke tool;
- of het iets is dat **gezien**, **berekend** of enkel **vermoed** werd;
- en wat het **niet** bewijst.

Zo kan je nakijken waar een bewering vandaan komt. Maar **controleerbaar is niet hetzelfde als juist**: een tool kan zich vergissen, en de agent kan een vermoeden opblazen tot een conclusie.

Werkt een agent beter mét REA? Een onafhankelijk team (*rea-lab*) deed 482 runs, met en zonder REA. Met REA lukten de opgaven niet vaker, en het duurde ongeveer dubbel zo lang. Een ander project (*leanrea*) gaf een agent enkel een kort instructiebestand en gewone commando's, en haalde bijna dezelfde score. Beide metingen zijn klein en gaan over oudere versies, maar de les is duidelijk: **meer tools geven niet vanzelf een beter resultaat**.

> **Case: waar agents wél uitblinken, een N64-game.** Chris Lewis liet AI-agents de matching decompilation van Super Mario 64 nadoen voor de Nintendo 64-game *Snowboard Kids*. Een agent schrijft C-code voor één functie, de originele compiler compileert die, en het resultaat wordt byte per byte vergeleken met het origineel. Klopt het, dan wordt het bewaard. Zo niet, dan probeert de agent opnieuw, of gaat de functie naar een mens. Met vier agents tegelijk was de game in **84 dagen** volledig gedecompileerd; slechts **4,8%** van de functies had nog een mens nodig. Waarom werkt het hier zo goed? Omdat de compiler een **automatische scheidsrechter** is: een poging is juist of fout, en een agent die gokt, wordt meteen betrapt. Maar identieke bytes is nog geen begrip: veel namen zijn nog nietszeggend. Dat idee van een automatische scheidsrechter is de kern van de volgende trend.

> **Case: decomp.dev stopt.** Sinds 2024 was decomp.dev het centrale overzicht van matching-decompilation-projecten, met een voortgangsbalk per game. Vroeger kostte zo'n project jaren werk van een team vrijwilligers. Volgens de beheerder kenden AI-modellen begin 2026 de tools van de community al, maar het resultaat vroeg nog veel opkuis, en soms speelden ze vals: code die dezelfde bytes oplevert, maar die geen ontwikkelaar zo zou schrijven. Nieuwere modellen schrijven zelf scripts die veel varianten van de broncode uitproberen tot de bytes kloppen, houden lange taken vol en zijn goedkoper. Het gevolg: forks die andermans project met AI "afmaken", een race naar halfwerkende pc-ports, en een ranglijst die een hol cijferspel werd. Daarom zijn het overzicht en het toevoegen van nieuwe projecten uitgeschakeld. De beheerder benadrukt dat AI met goede begeleiding en review enorm helpt. **Decompileren is bijna triviaal geworden; het moeilijke deel is nu kwaliteit, community en recht.**

**Kernpunt.** AI-agents maken reverse engineering goedkoper, maar begrijpen lukt vaker dan correct doen, en controleerbaar is niet hetzelfde als juist. Agents blinken uit waar een automatische scheidsrechter elke poging nakijkt.

---

## Trend 2: black-box reverse engineering met AI

Tot nu toe keken we bijna altijd *in* het programma. Wat als je enkel kijkt naar wat het programma doet, en een AI-agent het dan nabouwt? Dat is geen theorie meer: in oktober 2026 werd PhotoCraft bekend, een Photoshop-kloon in Rust, grotendeels geschreven door AI-agents.

### White-box of black-box?

| | White-box | Black-box |
|---|---|---|
| Waar kijk je naar? | De **code** zelf | Enkel het **gedrag**: wat gaat erin, wat komt eruit? |
| Wat leer je? | **Hoe** het werkt | **Wat** het doet |
| Voorbeelden | Diablo, Mario 64, Snowboard Kids | Ruffle, Wine, PhotoCraft |
| Mag het in de EU? | Decompileren: enkel onder strikte voorwaarden | Observeren en testen: ja |

Omdat observeren en testen in Europa altijd mag, ook als de licentie het verbiedt, kiezen nabouwprojecten bijna altijd black-box.

Het belangrijkste idee: **het origineel is de scheidsrechter**. In het Engels heet dat een **oracle**. Je werkt in vier stappen:

1. Maak een **invoer**: een bestand, een klik.
2. Voer die uit in het **origineel** en in je **nabouw**.
3. **Vergelijk** de uitvoer: pixels, tekst, bytes.
4. Is er een **verschil**, dan heb je een bug in de nabouw gevonden.

Dat deed Ruffle met Flash, en bij Snowboard Kids speelde de compiler die rol. Die lus is saai, eindeloos en automatisch te controleren: precies het soort werk waar agents goed in zijn.

### Clean room: twee teams en een muur

Black-box zegt hoe je kijkt. **Clean room design** zegt hoe je een team organiseert zodat je achteraf kan **bewijzen** dat je niets gekopieerd hebt.

1. **Team A** bestudeert het origineel en schrijft een beschrijving van het gedrag, zonder code.
2. **De muur**: iemand, vaak een jurist, controleert dat er geen code of namen doorsijpelen.
3. **Team B** heeft het origineel nooit gezien en bouwt enkel met die beschrijving.

Waarom die moeite? **Auteursrecht beschermt de code, niet het idee.** Wordt team B beschuldigd van kopiëren, dan kan het aantonen dat het de code nooit zag. In 1984 bouwde het bedrijf Phoenix zo een BIOS die werkte als die van IBM. Dat maakte de IBM-compatibele pc's mogelijk, de voorouders van je laptop.

### Clean room met AI-agents: drie nieuwe vragen

Wat als de twee teams AI-agents zijn? Dan komen er drie nieuwe vragen bij (examenstof).

1. **Het geheugen.** Een taalmodel is getraind op een groot deel van het internet. Zat daar de originele code in, of gelekte code? Dan was team B nooit echt schoon.
2. **De muur.** Bij mensen zijn er aparte kantoren en getuigen. Wie controleert dat een agent zich aan de regels hield? Een verklaring dat het clean room is, is geen bewijs.
3. **De grens.** Een venster bekijken is observeren. Maar een bestand in de installatiemap openen? De grens tussen black-box en white-box wordt vaag.

> **Case: PhotoCraft, Photoshop nagebouwd door agents.** Op 30 september 2026 verscheen de eerste commit van PhotoCraft: Photoshop, "rebuilt in pure Rust", volgens de makers met een clean room. Achter het project zit Brandon Thomas van ArtCraft. Binnen enkele weken volgden klonen van zes andere Adobe-programma's, zoals Illustrator en Premiere, en de samenvatting van de maker ging viraal: "Software is over." Volgens het project werkten ongeveer acht AI-agents tegelijk. Op 5 december 2026 had het 83.000 sterren en meer dan 650 bijdragers. Volgens hun eigen meting is het voor ongeveer 45% klaar voor professioneel werk: *early alpha*. Eric S. Raymond, een van de grondleggers van open source, tweette: "The end of software secrecy is almost upon us." Als agents elk programma kunnen nabouwen door te kijken wat het doet, blijft volgens Raymond enkel software op een server geheim.

> **Case: de muur van PhotoCraft, en de barsten erin.** PhotoCraft werkt met twee soorten agents, en één agent mag nooit beide rollen hebben. De **Observer** bedient Photoshop, kijkt enkel naar het venster, leest niets uit de installatiemap en schrijft enkel een beschrijving van het gedrag. De **Implementer** schrijft de code, mag Photoshop niet gebruiken, werkt met de beschrijving en publieke documentatie, en mag (een antwoord op vraag één) geen onthouden kennis van het model gebruiken over hoe Photoshop vanbinnen werkt.
>
> Het slimste stuk is de scheidsrechter. Een PSD-bestand bevat naast de lagen ook het eindbeeld zoals Photoshop het zelf berekende. Elke PSD is dus een gratis test: laat PhotoCraft de lagen samenstellen en vergelijk. Op hun testbestanden klopte dat voor 145 van de 258.
>
> Maar dan de barsten. Uit hun eigen documenten blijkt dat ze, om hun voortgang te meten, bestanden uit de installatie van Photoshop lazen, zoals de lijst met sneltoetsen. De Observer mag dat net niet: vraag drie, waar stopt observeren? Een adviesbureau (IQ Source) schreef: "I did not find that separation documented. I did not find evidence it was broken, either." Hun eigen regel vat het samen: "A statement that code is clean-room is not evidence." Clean room is een proces dat je moet kunnen aantonen, geen badge in een README.

> **Case: de ironie van "alles herschrijven in Rust".** Een satirische tweet: "Go rewritten in Rust. 0% faster. 100% more Rust.", volgens de tweet wel met echt meer dan zeven miljard tokens. De ironie in deze les: Ruffle en PhotoCraft, klonen van gereverse-engineerde software, zijn geschreven in de taal die zelf het moeilijkst te reverse engineeren is. Twee echte verhalen. **Bun**, de JavaScript-runtime, werd in mei 2026 door Claude van Zig naar Rust omgezet, ongeveer een miljoen regels; de kritiek was dat oude tests aangepast werden tot de nieuwe versie ze haalde. En in **Ubuntu 25.10** had het nieuwe Rust-commando `date` een fout, waardoor automatische updates niet meer werkten: geheugenveilig is niet hetzelfde als correct. De les: **elke rewrite is black-box reverse engineering van je eigen oude versie**, rare kantjes inbegrepen. De tests zijn je scheidsrechter. Pas je ze aan tot de nieuwe versie slaagt, dan gooi je je oracle weg.

**Kernpunt.** Black-box is hoe je kijkt, het oracle hoe je controleert, clean room hoe je bewijst dat je niets kopieerde. De vraag verschuift van "kan het?" naar "kan je aantonen hoe je het deed?".

---

## Recht, begrippen en conclusie

### Wat mag? De Europese regels

De regels staan in de **Europese Softwarerichtlijn** (2009/24/EG), in België omgezet in boek XI van het Wetboek van economisch recht.

| Wat wil je doen? | Mag het? |
|---|---|
| Een programma **observeren en testen** terwijl je het gebruikt | **Ja.** Een licentie kan dat niet verbieden |
| **Decompileren om een fout te herstellen** | **Ja**, voor wie het programma rechtmatig heeft, voor zover nodig (Europees Hof, *Top System*, 2021) |
| **Decompileren zodat een ander programma ermee kan samenwerken** | **Ja, strikt**: enkel als het onmisbaar is, en enkel de delen die je nodig hebt |
| Dat resultaat gebruiken om een **kopie** van het programma te maken | **Nee** |

Twee dingen om te onthouden:

- **Altijd** geldt de voorwaarde dat je het programma **rechtmatig** hebt. Een gelekte versie, zoals bij GTA VI, valt erbuiten.
- **Apart geregeld** zijn: een beveiliging kraken (DRM), bedrijfsgeheimen, octrooien, en inbreken in andermans systeem. Daar loop je het meeste risico.

Dit is geen juridisch advies. Twijfel je, vraag het aan een jurist.

> **Case: wat zeggen de rechters?**
>
> | Zaak | Wat gebeurde er? | Uitspraak |
> |---|---|---|
> | *SAS v. World Programming* (EU, 2012) | World Programming bouwde de statistische software van SAS na door ze te observeren en testen | **Mag**: de functies van een programma en de bestandsformaten zijn niet beschermd door auteursrecht |
> | *Google v. Oracle* (VS, 2021) | Google nam voor Android de namen en de structuur van de Java-API over, maar schreef de code zelf | **Mag** (fair use) |
> | *Blizzard v. bnetd* (VS, 2005) | De nagebouwde Battle.net-server uit deel 4, terwijl de licentie reverse engineering verbood | **Verloren**. In de EU kan een licentie dat niet verbieden: zelfde daad, ander recht |
> | *Nintendo v. Yuzu* (VS, 2024) | Een Switch-emulator die de sleutels van de console nodig had | Schikking van 2,4 miljoen dollar, project gestopt |
> | *Activision v. EngineOwning* (2024) | Cheats verkocht die de beveiliging omzeilden | 14,5 miljoen dollar |
>
> SAS tegen World Programming is voor ons de belangrijkste: het is precies het model van PhotoCraft en Ruffle. Het patroon: bijna nooit gaat het om decompileren op zich, wel om een beveiliging omzeilen, een contract, of code en bestanden verspreiden. **Je doel en wat je verspreidt bepalen het risico, niet de techniek**.

### Vijf vragen voor je begint

Voor je zelf aan reverse engineering begint, stel je jezelf vijf vragen:

1. Heb ik het **recht** om dit bestand te onderzoeken? Je moet het programma rechtmatig hebben.
2. Wat is mijn **doel**, en heb ik er wel reverse engineering voor nodig? Soms is er documentatie, of kan je het de maker gewoon vragen.
3. **Waar** doe ik het? Malware onderzoek je enkel in een afgesloten virtuele machine, nooit op je eigen laptop.
4. Wat doe ik met wat ik vind? Een lek meld je **gecoördineerd**: eerst aan de maker, zodat die tijd krijgt om het te herstellen, en pas daarna publiek.
5. **Wie** krijgt mijn gegevens te zien? Stuur je een programma of je eigen code naar een AI-dienst, dan deel je die gegevens met de aanbieder. Mag dat volgens de licentie, van je werkgever of van je klant?

Inbreken in andermans systeem is apart geregeld en meestal verboden. Maar sinds **15 februari 2023** heeft België een wettelijk kader voor wie een lek vindt in een systeem van iemand anders: je kan het melden bij het **CCB** (Centrum voor Cybersecurity België) zonder vervolgd te worden, onder strikte voorwaarden. Je gaat niet verder dan nodig om het lek aan te tonen, je handelt zonder kwaad opzet, je verwittigt de organisatie, en je maakt niets openbaar zonder toestemming van het CCB. Lees de regels op de website van het CCB voor je begint.

### Begrippenlijst

Deze begrippen moet je kunnen uitleggen, met een voorbeeld uit de les. Let vooral op de paren (disassembler en decompiler, statisch en dynamisch, white-box en black-box) en op de drie begrippen van de laatste trend, die samen horen: black-box is hoe je kijkt, het oracle is hoe je controleert, en clean room is hoe je bewijst dat je niets kopieerde.

| Begrip | Betekenis | Voorbeeld uit de les |
|---|---|---|
| **Reverse engineering** | Een afgewerkt product onderzoeken om te begrijpen hoe het werkt, zonder de broncode | De speler die de laadtijd van GTA Online verklaarde |
| **Ownership** | In Rust heeft elke waarde precies één eigenaar; doorgeven is verhuizen | `let b = a;` maakt `a` ongeldig (fout E0382) |
| **Borrowing** | Een waarde lenen: veel lezers of één schrijver, nooit samen | `&c` om te lezen, `&mut c` om te schrijven |
| **Option / Result** | Rust zonder null en zonder exceptions: `Some`/`None` en `Ok`/`Err` | `punten.get(5)` geeft `None`; `deel(10, 0)` geeft `Err` |
| **Disassembler** | Zet machinecode één op één om naar assembly: een vertaling | Het middelste venster van Ghidra |
| **Decompiler** | Maakt van machinecode leesbaardere, C-achtige pseudocode: een reconstructie | `klant` wordt `param_1`, 25 wordt `0x19` |
| **Statische analyse** | Een programma onderzoeken zonder het uit te voeren | `AP-2026` leesbaar terugvinden in het bestand |
| **Dynamische analyse** | Een programma onderzoeken terwijl het draait | De profiler bij GTA Online |
| **Symbolen / strippen** | Namen bij adressen in een programma / die namen verwijderen | 881 naar 72 symbolen, machinecode identiek; Diablo |
| **Threat model** | Tegen wie verdedig je, en hoeveel tijd en middelen heeft die? | Nieuwsgierige, cracker of gemotiveerd team; Denuvo en de twaalf weken |
| **Obfuscation** | Code bewust onleesbaar maken met hetzelfde gedrag | De structuur verbergen in één grote lus |
| **Virtualisatie** | Code omzetten naar een eigen, geheime instructieset met een eigen interpreter | Denuvo; niveau zes op de ladder |
| **Never trust the client** | Beslissingen horen op de server: wat de client weet en beslist, weet en beslist de cheater | *The Division*, Valorant; de kortingscode |
| **REA** | Geeft reverse-engineeringtools aan AI-agents, met een skill (instructies) en een MCP-server (tools); decompileert zelf niets | "Waar staat de kortingscode?" laten beantwoorden via Ghidra |
| **Controleerbaar ≠ juist** | Weten waar een bewering vandaan komt, is geen garantie dat ze klopt | Evidence van REA; 482 runs zonder betere slaagkans |
| **White-box / black-box** | In de code kijken / enkel het gedrag bekijken | Diablo en Mario 64 / Ruffle, Wine en PhotoCraft |
| **Oracle** | Het origineel als scheidsrechter: zelfde invoer, uitvoer vergelijken | Flash Player bij Ruffle, de PSD bij PhotoCraft |
| **Clean room** | Team A beschrijft het gedrag, team B bouwt zonder het origineel ooit te zien | Phoenix en de IBM-BIOS (1984); Observer en Implementer bij PhotoCraft |
| **Geheugenveilig** | Geheugenfouten zoals use-after-free kunnen niet voorkomen; Rust doet dat zonder garbage collector | 70% van de ernstige lekken bij Microsoft en Chrome zijn geheugenfouten |
| **Harvest now, decrypt later** | Nu versleuteld verkeer opslaan, later ontcijferen met een quantumcomputer | Daarom stap je nu al over op post-quantum (ML-KEM, hybride in TLS) |
| **Crypto-agility** | Weten welke cryptografie je gebruikt, en ze met een update kunnen vervangen | Het NSA-advies van 02/12/2026; `ring` zonder post-quantum |
| **Source map** | Koppelt geminificeerde code terug aan je originele bestanden | Een source map online zet je originele broncode in de DevTools |
| **Patch diffing** | Oude en nieuwe versie vergelijken om het gerepareerde lek te vinden | Patch Tuesday, Exploit Wednesday; CyberBinGym |
| **Anti-debugging** | De app controleert of iemand meekijkt; zelf ook code, dus te omzeilen | `IsDebuggerPresent`, root-detectie in bankapps |
| **Broken Object Level Authorization** | De server controleert niet van wie een object is | `/api/bestellingen/1043` van iemand anders |

### Conclusie: wat neem je mee?

1. **Compileren gooit informatie weg**, maar de logica blijft. Rust verbergt veel, niet alles.
2. **Alles wat je levert, kan gelezen worden.** Zet geen geheimen in je app, en neem beslissingen op de server.
3. **Bescherming koopt tijd**, geen veiligheid. Denk aan Denuvo.
4. **AI-agents maken reverse engineering goedkoop.** Maar begrijpen is niet hetzelfde als correct doen, en controleerbaar is niet hetzelfde als juist.
5. **Nabouwen zonder te kijken mag in Europa**, maar als je zegt dat het clean room is, moet je het kunnen **aantonen**.

**Oefen legaal.** Het beste legale oefenterrein is je eigen project. Bouw een release en kijk wat je terugvindt: namen, paden, sleutels. Je zal verrast zijn.

En onthoud bij elke bewering, van een tool, van een agent, van een GitHub-project of van deze les, drie vragen: **wie zegt dit, over welk bestand, en hoe controleer ik het?**

**Om over na te denken.** Stel dat een AI-agent in een week een programma van je concurrent kan nabouwen, enkel door te kijken wat het doet. Mag dat? Denk aan het verschil tussen idee en code, aan *SAS tegen World Programming* en aan de clean room. Draai het dan om: wat betekent dat voor je eigen product? Wat blijft er nog geheim?

---

## Bronnen

**Eigen proef (30/11 en 01/12/2026):** `bron/voorbeelden/` (broncode en `meet.sh`), Hopper, rustc 1.99.1, Apple clang 21 (macOS op ARM64).

**Rust**
- *The Rust Programming Language*: doc.rust-lang.org/book
- Cargo Book, *Profiles*: doc.rust-lang.org/cargo/reference/profiles.html
- Microsoft Security Blog, *Unveiling RIFT: Enhancing Rust malware analysis through pattern matching* (27/06/2025)
- Microsoft Security Response Center, *A proactive approach to more secure code* (16/07/2019); The Chromium Projects, *Memory safety*
- CISA en FBI, *Product Security Bad Practices*, versie 2 (01/2025)
- Google Security Blog, *Eliminating Memory Safety Vulnerabilities at the Source* (25/09/2024) en *Rust in Android: move fast and fix things* (13/11/2025)
- LWN, *The end of the kernel Rust experiment* (12/2025); M. Ojeda, patch *rust: conclude the Rust experiment* (13/12/2025)
- The Register, over het Rust-onderzoek van Galen Hunt bij Microsoft (24/12/2025)
- Microsoft TypeScript Blog, *A 10x Faster TypeScript* (11/03/2025)

**Wat is reverse engineering, en waarom nuttig**
- NCSC (2017), over WannaCry
- EPA (18/09/2015); Contag e.a., IEEE S&P 2017
- A. Tridgell, *How Samba was written* (08/2003)

**Bescherming**
- B. Barak e.a., *On the (Im)possibility of Obfuscating Programs*, CRYPTO 2001, ePrint 2001/069

**AI en reverse engineering**
- S. Doria e.a., *Humans vs. Machines: A Comparison With AI Agents in Software Reverse Engineering*, arXiv 2610.14960 (10/2026)
- L. A. Wijayadi e.a., *CyberBinGym: Can AI Agents Turn Binary Patches into Real Exploits?*, arXiv 2611.10723 (11/2026)
- NSA, *Immediate Actions to Push Toward Post-Quantum* (02/12/2026), en gezamenlijke verklaring NSA, CISA en ONCD, via Breaking Defense en The Quantum Insider (02/12/2026)
- NIST, FIPS 203 (ML-KEM) en FIPS 204 (ML-DSA) (13/08/2024)
- Europese Commissie, *A Coordinated Implementation Roadmap for the Transition to Post-Quantum Cryptography* (06/2025)
- A. Harvey en W. Pearce, Rust Foundation, *Rust, Post-Quantum Cryptography, and You* (04/12/2026, bijgewerkt 05/12/2026)

**REA**
- github.com/morluto/rea: README en `docs/`, onder meer over Evidence (v7.0.0, 30/11/2026); rea.tools
- github.com/pablodiazjorge/rea-lab; github.com/aicodeking/leanrea

**Tools**
- hex-rays.com/pricing (12/2026); binary.ninja; hopperapp.com; rada.re
- NSA, persberichten (05/03/2019 en 04/04/2019); en.wikipedia.org/wiki/Ghidra; github.com/NationalSecurityAgency/ghidra
- GhidraMCP, JADX, ILSpy: GitHub, geraadpleegd op 30/11/2026

**Cases: games**
- t0st, *How I cut GTA Online loading times by 70%*, nee.lv (28/02/2021); Game Developer (15/03/2021)
- github.com/diasurgical/devilution (README); DevilutionX-releases
- github.com/n64decomp/sm64 (Makefile); TorrentFreak (08/05/2020)
- fabricmc.net/2025/10/31/obfuscation.html; minecraft.wiki, *Java Edition 26.1-snapshot-1*
- W. M. Volckmann II, *Revenue effects of Denuvo digital rights management on PC video games*, Entertainment Computing 52 (2025), doi 10.1016/j.entcom.2024.100885; heise (2024); Digital Foundry
- Game Developer (27/04/2016), over *The Division*; Riot Games, *Demolishing wallhacks with Valorant's fog of war* (14/04/2020)
- C. Lewis, blog.chrislewis.au (27/11/2025, 26/08/2026)
- decomp.dev, *Sunsetting decomp.dev* (geraadpleegd op 05/12/2026)
- Cybernews, onderzoek naar 156.080 iOS-apps (uitgevoerd 10/2024, gepubliceerd 03/2025)
- Symantec Threat Hunter Team, *Mobile App Supply Chain Vulnerabilities Could Endanger Sensitive Business Information* (01/09/2022)
- OWASP API Security Top 10 (2023), API1: Broken Object Level Authorization

**Praktijk: GTA VI**
- github.com/github/dmca: 2026/11/2026-11-24-take-two.md, 2026/12/2026-12-01-take-two*.md, 2026-12-03-take-two*.md
- github.com/fxceless/blackbebec (docs/architecture.md, docs/findings.md, 04/12/2026); github.com/ProjectLeonida/Mandy-MacOS (README); READMEs en commits van de andere projecten op GitHub (geraadpleegd op 05/12/2026)
- Notebookcheck (22/11, 23/11, 01/12/2026); XDA Developers (12/2026); Decrypt (24/11/2026)
- Daily Caller (25/11/2026); Bitdefender (26/11/2026)

**Praktijk: Adobe**
- Video Game History Foundation, *87% Missing* (10/07/2023)
- Zscaler, *Hacking Team leak: Flash 0-day* (07/2015)
- Adobe, *Flash Player EOL*; ruffle.rs/blog (04/11/2026); github.com/ruffle-rs/ruffle (CONTRIBUTING.md, tests/README.md); itch.io (11/2026)
- github.com/ValveSoftware/wine/pull/310; gitlab.winehq.org/wine/wine MR 10004; Wine Clean Room Guidelines

**Trend 2: black-box, clean room, PhotoCraft en Rust**
- en.wikipedia.org/wiki/Clean-room_design (Phoenix, 1984)
- github.com/storytold/photocraft: README, docs/target-app-parity.md en andere documenten in `docs/` (geraadpleegd op 05/12/2026); github.com/storytold/craft-contrib, standards/clean-room.md
- IQ Source, *A Photoshop Clone From Public Specs* (15/10/2026)
- E. S. Raymond, x.com/esrtweet (05/10/2026)
- x.com/Tmeister (tweet "Go rewritten in Rust"); heise, *AI Porting: Claude Rewrites Bun Codebase in Rust* (15/05/2026); OMG! Ubuntu over de `date`-bug in Ubuntu 25.10 (10/2025)

**Recht**
- Richtlijn 2009/24/EG, artikelen 5, 6 en 8
- Hof van Justitie, C-13/20 *Top System* (06/10/2021), ECLI:EU:C:2021:811
- Hof van Justitie, C-406/10 *SAS Institute v. World Programming* (02/05/2012)
- *Google v. Oracle*, 593 U.S. 1 (2021)
- *Davidson & Associates v. Jung* (Blizzard v. bnetd), 422 F.3d 630 (8th Cir. 2005)
- Nintendo Life over Yuzu (03/2024); TorrentFreak over EngineOwning (2024)
- CCB, kader voor het melden van kwetsbaarheden (sinds 15/02/2023; NIS2-wet van 26/04/2024); DLA Piper, *Ethical hacking is now allowed under Belgian law* (06/2023)
