# Verslag labo: WebAssembly in de browser en daarbuiten

Naam:
Klas:
Datum:
Browser en versie (bv. Chrome 158):

---

## Deel 1: een module met de hand

### 1.1 Voorspelling

- Wat logt `add(2, 3)`, wat geeft het terug, en welke regel logt:
- Grootte van de `.wasm`:
- Eerste vier bytes:

### 1.2 Bouwen en laden

- Grootte en eerste 8 bytes; wat betekent `01 00 00 00`?:
- Wat de console toont:
- `Content-Type`, en waarom precies dat type:
- Wat ontbreekt in Sources, vergeleken met `optellen.wat`:

### 1.3 Types

| Aanroep | Voorspelling `add` | Resultaat `add` | Resultaat `jsAdd` | Wat deed Wasm met de waarde? |
|---|---|---|---|---|
| `add(2.9, 3.9)` | | | | |
| `add("2", "3")` | | | | |
| `add("hallo", 3)` | | | | |
| `add(2147483647, 1)` | | | | |

### Reflectievragen deel 1

1.
2.

---

## Deel 2: wanneer is Wasm sneller?

### 2.1 De lijm

- Welke functie krijgt eigen lijm, welke niet:
- De functie die een string in het geheugen zet, en wat ze met elk teken doet:

### 2.2 Drie soorten rekenwerk

| Functie | Voorspelling | JavaScript | WebAssembly | Wasm is … zo snel |
|---|---|---|---|---|
| `fib(35)` | | | | |
| `collatz(300000)` | | | | |
| `mandelbrot(600)` | | | | |

Tweede meting ongeveer hetzelfde?

### 2.3 Oversteken

Voorspelde volgorde (snel → traag):

| Variant | Mediaan |
|---|---|
| A: JavaScript, per woord | |
| B: Wasm, per woord | |
| C: Wasm, één keer | |

Mijn regel code voor variant C:

```js

```

### Reflectievragen deel 2

1.
2.

---

## Deel 3: de sandbox en WASI

### 3.1 Lezen

- Wat het programma probeert, en of het om toestemming vraagt:
- Drie imports en waarvoor ze dienen:

### 3.2 Zonder toestemming

- Voorspelling:
- Uitvoer (en aantal omgevingsvariabelen):
- Waarom "bestaan" de bestanden niet:

### 3.3 Een map meegeven

| Bestand | Voorspelling | Resultaat |
|---|---|---|
| `/data/boodschappen.txt` | | |
| `/data/../geheim.txt` | | |
| `/etc/passwd` | | |

### 3.4 Zonder sandbox

- Uitvoer (en aantal omgevingsvariabelen):

### Reflectievragen deel 3

1.
2.

---

## Afsluitende reflectie

A.

B.
