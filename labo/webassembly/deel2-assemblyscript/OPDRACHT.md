# Deel 2: wanneer is Wasm sneller? (18 minuten)

**Theorie:**
- slide 13–14: de JIT-compiler, aannames en deoptimalisatie
- slide 17: waarom Wasm in de engine anders werkt
- slide 27: AssemblyScript
- slide 28: benchmark JavaScript versus WebAssembly
- slide 29: is WebAssembly altijd sneller?
- slide 43: tekst delen met JavaScript (string builtins)
- slide 46: glue code

## Leerdoelen

- Je kan code uit een andere taal naar Wasm compileren en vanuit JavaScript aanroepen.
- Je kan glue code herkennen en uitleggen waarom ze nodig is.
- Je kan meten wanneer Wasm sneller is dan JavaScript, en het verschil verklaren.

## Het project

| Bestand | Wat |
|---|---|
| `assembly/rekenen.ts` | vier functies in **AssemblyScript**: TypeScript-syntax met echte types (slide 27) |
| `rekenen-js.js` | dezelfde vier functies in JavaScript |
| `benchmark.js` | meet de functies en toont de resultaten op de pagina |

## 2.1 Bouwen en de lijm lezen (4 min)

1. Open `assembly/rekenen.ts`. Drie functies krijgen en geven enkel getallen (`fib`, `collatz`, `mandelbrot`). `telKlinkers` krijgt een **string**.
2. In terminal 2: `npm run asc`. De compiler maakt in `build/` twee bestanden: `rekenen.wasm` (de module) en `rekenen.js` (de lijmcode die AssemblyScript voor jou schreef).
3. Open `build/rekenen.js` en zoek `adaptedExports`.
   **Noteer:**
   - Welke van de vier functies krijgt een eigen stukje lijm, en welke niet?
   - Welke functie zet een JavaScript-string in het geheugen van de module? Wat doet ze met elk teken?

## 2.2 Drie soorten rekenwerk (5 min)

Open http://localhost:8080/deel2-assemblyscript/. Dezelfde code draait in JavaScript en in Wasm:

| Functie | Soort rekenwerk |
|---|---|
| `fib(35)` | veel functieaanroepen, zoals op slide 28 |
| `collatz(300000)` | gehele getallen die heel groot worden |
| `mandelbrot(600)` | kommagetallen |

1. **Voorspelling:** is Wasm voor elke functie sneller, even snel of trager? Hoeveel keer? (Slide 28 vond 3× voor `fib`.)
2. Klik op **Meet het rekenwerk**. Dat duurt een paar seconden. Doe intussen niets anders op je computer.
3. **Noteer** de tabel. Klik een tweede keer: zijn de cijfers ongeveer hetzelfde?

## 2.3 Oversteken (6 min)

De pagina telt ook de klinkers in 500 000 korte woorden, op drie manieren:

| Variant | Hoe |
|---|---|
| A | JavaScript, één aanroep per woord |
| B | Wasm, één aanroep per woord: 500 000 keer van JavaScript naar Wasm, telkens door de lijm uit 2.1 |
| C | Wasm, één aanroep met alle woorden samen in één tekst: **die schrijf je zelf** |

1. Open `benchmark.js` en zoek de functie `variantC`. Vervang de regel met `TODO` door één regel die `wasm.telKlinkers` één keer aanroept met alle woorden samen. Tip: `woorden.join(' ')`.
2. **Voorspelling:** zet A, B en C in volgorde, van snel naar traag.
3. Herlaad de pagina en klik op **Meet A, B en C**. Controleer onder de tabel dat de drie varianten evenveel klinkers tellen.
4. **Noteer** de tabel en je regel code.

## Bonus

Alleen als je tijd over hebt.

1. **Andere browser.** Meet in Firefox of Safari. Verschillen de verhoudingen?
2. **Kleinere getallen.** Zet in `benchmark.js` `COLLATZ_N` op `100_000`, herlaad en meet opnieuw. Wat gebeurt er met de verhouding bij `collatz`? Tip: voor startgetallen onder 100 000 blijven alle getallen in de reeks kleiner dan 2³¹ = 2 147 483 648, voor startgetallen onder 300 000 niet.
3. **De eerste run.** De console toont elke run apart. Welke run van Wasm is soms trager dan de andere? Lees de uitleg bij slide 17 over hoe V8 Wasm compileert.

## Reflectievragen (3 min)

1. **Wanneer loont Wasm?**
   - Bij welke functie won Wasm het meest, en bij welke bijna niets? Tip: in Wasm is `x` in `collatz` een `i64` (slide 17). In JavaScript is elk getal een kommagetal, maar een JIT rekent met snelle gehele getallen zolang hij mag aannemen dat ze klein genoeg zijn (slide 13–14). Wat gebeurt er met die aanname bij `collatz`?
   - Slide 28 vond 3× voor `fib`. Geef twee redenen waarom jouw verhouding anders is.
2. **Oversteken.** Verklaar de volgorde van A, B en C met de lijmcode uit 2.1 en de vuistregel op slide 29. Welke functie van Wasm 3.0 (slide 43) pakt precies dit probleem aan?
