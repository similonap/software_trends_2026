# Labo WebAssembly: voorbeeldoplossing en modelantwoorden (docent)

> Deze map is **niet** voor studenten. De opgave staat in `labo/webassembly/`.

**Formule:** 60 minuten, één project, één `npm install`. Studenten hebben enkel Node en Chrome nodig; een coding agent is niet nodig. Ze voorspellen, meten en verklaren zelf, en schrijven maar een paar regels code. Per deel zijn er twee reflectievragen, en twee afsluitende vragen.

**Wat getest is:** alle code, commando's en metingen hieronder zijn uitgevoerd op 29 november 2026:
- macOS, Node 24.18, Chrome 158 (headless, via Puppeteer)
- wabt 1.0.39, AssemblyScript 0.28.21
- `lezer.wasm` gebouwd met Rust 1.99.1 voor `wasm32-wasip1`
- het hele labo één keer doorlopen in een verse kopie met enkel de bestanden uit git (`npm ci`, alle npm-scripts, alle pagina's, alle commando's van deel 3)

**Wat niet getest is:**
- **Windows**: niet getest. De npm-scripts gebruiken geen shell-specifieke commando's. Git Bash verandert wel argumenten die met `/` beginnen (bv. `/data/boodschappen.txt`) in Windows-paden; daarom staat in de opgave dat studenten PowerShell of cmd gebruiken. Wie toch Git Bash gebruikt, zet ervoor `MSYS_NO_PATHCONV=1`.
- **Firefox en Safari** (bonus in deel 2): niet gemeten.
- **De DevTools-interface** (deel 1.2, stap 4 en 5) is niet met de hand doorlopen. Via het DevTools-protocol is wel nagekeken dat Chrome de module onder haar eigen URL (`deel1-wat/optellen.wasm`) als tekst toont, met de inhoud die hieronder staat.
- **De tijden per opdracht** zijn een inschatting, niet gemeten met studenten.

Absolute tijden hangen af van de machine en de browserversie. De verhoudingen zijn wat telt.

Deze map bevat het volledige project met de oplossingen ingevuld:
- `deel1-wat/optellen.wat`: met de bonusfunctie `maal`;
- `deel2-assemblyscript/benchmark.js`: met variant C ingevuld;
- `deel3-wasi/start.mjs`: met de map `/data` als preopen, en de bonus in commentaar.

## Praktische aandachtspunten voor de docent

- **Voorbereiding:** laat studenten thuis `npm install` en `npm run controle` doen. Dat is de enige installatie.
- **Twee terminals:** `npm start` blijft het hele labo draaien in terminal 1. De rest gebeurt in terminal 2. Is poort 8080 bezet: `npm start -- 8081`.
- **Opnieuw bouwen:** de server stuurt `Cache-Control: no-store`, dus na `npm run wat` of `npm run asc` volstaat herladen.
- **Vergeten te bouwen:** de pagina's tonen dan *"Bouwde je ze al met npm run wat?"* of *"Bouwde je ze met npm run asc?"*.
- **Deel 3:** Node toont bij elke start een `ExperimentalWarning` voor WASI. Dat is normaal.
- **`lezer.wasm` opnieuw bouwen** (enkel als je `main.rs` wijzigt; studenten hebben geen Rust nodig):
  ```
  rustup target add wasm32-wasip1
  cd deel3-wasi/bron && cargo build --release --target wasm32-wasip1
  cp target/wasm32-wasip1/release/lezer.wasm ../lezer.wasm
  ```
  Met dezelfde toolchain is het resultaat byte voor byte gelijk (61 795 bytes).
- **Idee voor een klassikale demo (niet getest):** draai dezelfde `lezer.wasm` met Wasmtime om de draagbaarheid te tonen: `wasmtime run --dir deel3-wasi/data::/data deel3-wasi/lezer.wasm /data/boodschappen.txt /data/../geheim.txt`.

---

## Deel 1: een module met de hand

### Resultaten

**1.1 en 1.2**
- De console toont `resultaat: 5` (door `call $callback`) en `add(2, 3) geeft terug: 5`.
- `optellen.wasm` is **74 bytes**, zoals op slide 20.
- De eerste 8 bytes zijn `00 61 73 6d 01 00 00 00`:
  - `00 61 73 6d` is het magic number `\0asm`;
  - `01 00 00 00` is versie 1, met de minst significante byte eerst (*little endian*).
- `Content-Type: application/wasm`. Met een ander type weigert Chrome de module (gemeten): `TypeError: Failed to execute 'compile' on 'WebAssembly': Incorrect response MIME type. Expected 'application/wasm'.` Met `WebAssembly.instantiate` op een `ArrayBuffer` lukt het wel, maar dan zonder streaming compilation.
- In Sources toont Chrome:
  ```wat
  (module
    (func $math.callback (;0;) (import "math" "callback") (param i32))
    (func $add (;1;) (export "add") (param $var0 i32) (param $var1 i32) (result i32)
      (local $var2 i32)
      local.get $var0
      local.get $var1
      i32.add
      local.set $var2
      local.get $var2
      call $math.callback
      local.get $var2
    )
  )
  ```
  Het commentaar en de namen `$a`, `$b` en `$sum` ontbreken (`$var0`, `$var1`, `$var2`). De namen van de import en de export staan er wel.

**1.3**

| Aanroep | `add` | `jsAdd` | Wat deed Wasm? |
|---|---|---|---|
| `add(2.9, 3.9)` | `5` | `6.8` | afgekapt naar gehele getallen: 2 + 3 |
| `add("2", "3")` | `5` | `"23"` | strings omgezet naar getallen; JS plakt de strings aan elkaar |
| `add("hallo", 3)` | `3` | `"hallo3"` | `"hallo"` wordt `NaN` en dan `0` |
| `add(2147483647, 1)` | `-2147483648` | `2147483648` | overflow: een `i32` loopt rond |

Elke waarde die van JavaScript naar Wasm gaat, wordt omgezet naar het type in de signatuur (`i32`, met de regels van `ToInt32`). Wasm kent enkel getallen.

**Bonus:** met `maal` wordt het bestand **90 bytes** (+16). `wasm.maal(6, 7)` geeft `42`.

### Modelantwoorden reflectievragen deel 1

1. **Voorspelbaar.**
   - Bij `add` staat in het bestand dat `$a` en `$b` een `i32` zijn en dat `i32.add` een optelling van gehele getallen is. De engine kan dat meteen naar één machine-instructie vertalen: niets te raden, dus ook niets terug te draaien (slide 17).
   - Bij `jsAdd` moet de JIT eerst observeren welke types binnenkomen en optimaliseren op die aanname (slide 13). 1.3 toont waarom dat nodig is: met getallen telt `+` op, met strings plakt hij aan elkaar.
   - Komt er na duizend getallen plots een string, dan klopt de aanname niet meer en gooit de engine de geoptimaliseerde code weg: deoptimalisatie (slide 14). Daarom zijn de prestaties van JavaScript minder voorspelbaar.
2. **Leesbaar.**
   - Ontwerpdoel 2, *readable and debuggable* (slide 5): de browser toont het binaire formaat weer als tekst, zodat je kan lezen en debuggen wat er draait.
   - Namen van parameters en commentaar heeft de machine niet nodig, dus `wat2wasm` laat ze weg (met `--debug-names` blijven de namen bewaard in een aparte *name*-sectie). De namen van imports en exports zijn wel nodig: JavaScript koppelt op naam.
   - Goed antwoord als extra: een `.wasm` uit een npm-pakket kan je dus wel lezen, maar zonder de namen en het commentaar van de auteur. Dat maakt controleren moeilijk (slide 60).

---

## Deel 2: wanneer is Wasm sneller?

### Resultaten

**2.1**
- Enkel `telKlinkers` krijgt een eigen stukje lijm in `adaptedExports`. `fib`, `collatz` en `mandelbrot` gaan rechtstreeks door (via `Object.setPrototypeOf(…, exports)`).
- De functie is `__lowerString`. Ze reserveert geheugen in de module (`exports.__new`, 2 bytes per teken), kopieert de string teken per teken (`charCodeAt`) als UTF-16 in het lineaire geheugen, en geeft het adres (een getal) door aan Wasm.
- `build/rekenen.js` is 64 regels lang. `rekenen.wasm` is 4 470 bytes.

**2.2** (mediaan van 5 runs, vier metingen in twee verschillende kopieën)

| Functie | JavaScript | WebAssembly | Wasm is … zo snel |
|---|---|---|---|
| `fib(35)` | 42–45 ms | 31–33 ms | 1,3–1,4× |
| `collatz(300000)` | 200–211 ms | 65–67 ms | 3,0–3,1× |
| `mandelbrot(600)` | 62–67 ms | 60–61 ms | 1,0–1,1× |

**2.3** (mediaan van 5 runs, vier metingen)

| Variant | Mediaan |
|---|---|
| A: JavaScript, per woord | 19–23 ms |
| B: Wasm, per woord (500 000 oversteken) | 48–54 ms |
| C: Wasm, één keer (`wasm.telKlinkers(woorden.join(' '))`) | 19–20 ms |

Volgorde: C ≈ A, dan B. Alle drie tellen 1 495 080 klinkers.

**Bonus 2** (`COLLATZ_N = 100_000`): JS 19–23 ms, Wasm 24–28 ms, dus **0,8×**: het voordeel van Wasm verdwijnt helemaal. Nagemeten in Node: tot startgetal 100 000 is de grootste waarde in de reeks 1,57 × 10⁹, onder 2³¹ ≈ 2,15 × 10⁹. Tot 300 000 is dat 2,46 × 10¹⁰.

**Bonus 3:** de eerste Wasm-run van `collatz` (±134 ms) en `mandelbrot` (±137 ms) is ongeveer twee keer zo traag als de volgende (±65 en ±60 ms). Ook V8 compileert Wasm in twee stappen: eerst snel met Liftoff, daarna de functies die vaak lopen met de optimaliserende compiler (slide 17). Verschil met de JIT voor JavaScript: daar wordt niets geraden, dus valt er ook niets terug te draaien.

### Modelantwoorden reflectievragen deel 2

1. **Wanneer loont Wasm?**
   - **Het meest bij `collatz`** (±3×). De getallen in de reeks worden groter dan 2³¹. Een JIT rekent snel met kleine gehele getallen zolang die aanname klopt (slide 13). Hier klopt ze niet meer: JavaScript moet terugvallen op kommagetallen, en `%` op kommagetallen is traag (slide 14). In Wasm is `x` een `i64`: dat staat in het bestand, dus de engine gebruikt meteen 64-bit instructies voor gehele getallen (slide 17). Bonus 2 bevestigt het: met getallen die in 32 bit passen, is het verschil weg.
   - **Bijna niets bij `mandelbrot`.** Het zijn kommagetallen, en in JavaScript is elk getal al een kommagetal. De aanname van de JIT klopt dus altijd, en de geoptimaliseerde code is even goed als die van Wasm.
   - **`fib`** zit ertussen (±1,3×): veel functieaanroepen, die de JIT ook goed optimaliseert.
   - **Waarom niet de 3× van slide 28?** Elk van deze redenen telt:
     - een andere machine en een andere browserversie (Chrome 157 op slide 28);
     - C met `emcc -Os` tegenover AssemblyScript;
     - een andere `n`;
     - een microbenchmark meet één ding, en verschilt van run tot run;
     - JavaScript-engines worden elk jaar sneller.
2. **Oversteken.**
   - **B is het traagst.** Elke aanroep gaat door `__lowerString`: geheugen reserveren en elk teken kopiëren, 500 000 keer. Dat kost meer dan het tellen zelf.
   - **C** kopieert één keer alles en telt dan volledig binnen Wasm. Daardoor is C even snel als JavaScript, maar niet sneller: klinkers tellen is eenvoudig werk dat de JIT ook goed doet.
   - **De vuistregel van slide 29:** weinig oversteken, veel rekenwerk binnen de module.
   - **Wasm 3.0 functie 10, JS string builtins (slide 43):** Wasm gebruikt de string van JavaScript rechtstreeks, zonder omzetting of kopie. Daarmee verdwijnt het grootste deel van de kost van B. De lijm die AssemblyScript in dit labo genereert, kopieert nog.

---

## Deel 3: de sandbox en WASI

### Resultaten

**3.1**
- Het programma leest elk argument als bestand en drukt de inhoud of de fout af. Daarna telt het de omgevingsvariabelen en zoekt het `API_SLEUTEL`. Het vraagt nergens om toestemming.
- `npm run imports` toont 13 imports uit `wasi_snapshot_preview1`:

| Import | Waarvoor |
|---|---|
| `args_sizes_get`, `args_get` | de argumenten opvragen |
| `environ_sizes_get`, `environ_get` | de omgevingsvariabelen opvragen |
| `fd_prestat_get`, `fd_prestat_dir_name` | opvragen welke mappen het programma meekreeg |
| `path_open` | een bestand openen, relatief tegenover zo'n map |
| `fd_read`, `fd_write`, `fd_close` | lezen, schrijven (naar het scherm), sluiten |
| `fd_fdstat_get`, `fd_filestat_get` | informatie over een bestand opvragen |
| `proc_exit` | het programma stoppen |

**3.2** (zonder preopens)
```
FOUT /data/boodschappen.txt: No such file or directory (os error 44)
FOUT deel3-wasi/geheim.txt: No such file or directory (os error 44)
Omgevingsvariabelen die ik zie: 0
API_SLEUTEL: niet gevonden
```

**3.3** (met `'/data': dataMap`)

| Bestand | Resultaat |
|---|---|
| `/data/boodschappen.txt` | OK: `brood`, `kaas`, `appels`, `koffie` |
| `/data/../geheim.txt` | `Capabilities insufficient (os error 76)` |
| `/etc/passwd` | `No such file or directory (os error 44)` |

Ook getest: een symbolische link in `data/` die naar `../geheim.txt` wijst, geeft ook `Capabilities insufficient`. Hetzelfde geldt voor `/data/../../package.json`.

**3.4**
```
OK   deel3-wasi/geheim.txt
wachtwoord van de databank: hunter2
Omgevingsvariabelen die ik zie: 88
```
Het aantal hangt af van de computer. Via `npm run` komen er ook variabelen van npm zelf bij.

**Bonus:** met `env: { API_SLEUTEL: 'test-123' }` ziet het programma 1 omgevingsvariabele en drukt het `API_SLEUTEL = test-123` af.

### Modelantwoorden reflectievragen deel 3

1. **Standaard niets.**
   - **Zonder preopens** bestaat er voor de module geen bestandssysteem: ze kan een bestand enkel openen met `path_open` *relatief tegenover een map die ze meekreeg*. Ze zag ook geen enkele omgevingsvariabele. Dat is het capability-model: standaard niets, en elke toegang krijgt het programma expliciet mee (slide 51, 58).
   - **Wie beslist?** Het programma probeert gewoon alles. `start.mjs`, de host, beslist wat het krijgt: één map, onder een naam die het echte pad verbergt.
   - **`/data/../geheim.txt`** lukt niet omdat de capability een *map* is, geen tekst die met `/data` begint. De runtime controleert dat het pad binnen die map blijft, en weigert met `ENOTCAPABLE` (*Capabilities insufficient*), ook via een symbolische link.
   - **Tegenover `gewoon.mjs`:** dat programma kan alles wat de gebruiker kan, en ziet al zijn omgevingsvariabelen. Beperken zou je er achteraf bij moeten doen (slide 51).
2. **Zo sterk als de runtime.**
   - Het capability-model is een afspraak. Of het echt werkt, hangt af van de code van de runtime die het afdwingt. Node implementeert de WASI-functies, maar belooft zelf niet dat het een veilige sandbox is. Een fout in die code is een ontsnapping.
   - Zelfs Wasmtime, de referentie-runtime met een sterke focus op security, had in 2026 sandbox-escapes, waarvan twee in de standaardinstelling met score 9,9 (slide 59).
   - Voor niet-vertrouwde code, zoals tools van een AI-agent, kies je dus een runtime die daarvoor gebouwd is, zoals Wasmtime (Microsofts Wassette draait er bovenop, slide 54, 63). Je geeft enkel de capabilities die nodig zijn, en je houdt de runtime up-to-date.

---

## Afsluitende reflectie: kern van een goed antwoord

**A. Vervangt Wasm JavaScript?** Twee of meer van:
- Wasm kent enkel getallen: strings werden in deel 1 `NaN`/`0`, kommagetallen werden afgekapt.
- Wasm heeft JavaScript nodig om geladen te worden (`main.js`, slide 21) en om tekst door te geven (`__lowerString` in deel 2). Het heeft ook geen toegang tot de DOM (slide 30).
- De winst hangt af van het soort rekenwerk: ±3× bij `collatz`, ±1,3× bij `fib`, niets bij `mandelbrot`.
- Oversteken kost tijd: variant B was meer dan twee keer zo traag als JavaScript.

Conclusie: complementair. Wasm voor de zware rekenkern, JavaScript voor UI, DOM en lijm.

**B. Code van anderen draaien.**
- **Aanraden:**
  - elke plug-in of tool in een eigen Wasm-sandbox, in een runtime die gebouwd is voor niet-vertrouwde code (Wasmtime);
  - enkel de capabilities die nodig zijn: één map, geen omgevingsvariabelen, geen netwerk (deel 3);
  - de runtime up-to-date houden (slide 59);
  - de `.wasm`-bestanden behandelen als dependency: vaste versie, integriteitscontrole (slide 60).
- **Wat de sandbox niet oplost:**
  - fouten binnenin de module (een buffer overflow in C blijft een buffer overflow, slide 60);
  - misbruik van wat de module wél mocht: de map die ze meekreeg, de data die ze ziet;
  - prompt injection: een tool die het model misleidt (slide 63);
  - fouten in de runtime zelf (slide 59).
