# Deel 1: een module met de hand (12 minuten)

**Theorie:**
- slide 5: de vier ontwerpdoelen
- slide 13–14: de JIT-compiler en zijn aannames
- slide 17: waarom Wasm in de engine anders werkt
- slide 20: de formaten `.wat` en `.wasm`
- slide 21: een module laden en aanroepen

## Leerdoelen

- Je kan een kleine `.wat`-module lezen en naar `.wasm` compileren.
- Je kan uitleggen hoe een pagina een module laadt en haar exports aanroept.
- Je kan uitleggen wat statische types (`i32`) betekenen voor de waarden die je doorgeeft.

## Het project

`optellen.wat` is de module van slide 20. `main.js` laadt ze zoals op slide 21 en geeft een JavaScript-functie `callback` mee in het import-object. Draait `npm start` nog niet? Start het dan in terminal 1.

## 1.1 Lezen en voorspellen (2 min)

Open `deel1-wat/optellen.wat`.

**Noteer** je voorspelling:
1. Wat logt de module als JavaScript `add(2, 3)` aanroept, en wat geeft `add` terug? Welke regel in de `.wat` zorgt voor het loggen?
2. Hoe groot wordt het `.wasm`-bestand: ongeveer 10, 100, 1000 of 10 000 bytes?
3. Wat zijn de eerste vier bytes van elk `.wasm`-bestand (slide 20)?

## 1.2 Bouwen en laden (4 min)

1. In terminal 2: `npm run wat`. Dat maakt `deel1-wat/optellen.wasm`.
2. Open http://localhost:8080/deel1-wat/ en open de console (F12).
3. **Noteer** de grootte, de eerste 8 bytes en wat de console toont. Klopten je voorspellingen? De eerste 4 bytes zijn het *magic number*. Wat zou `01 00 00 00` betekenen?
4. Ga in DevTools naar **Network**, herlaad de pagina en klik op `optellen.wasm`. **Noteer** de `Content-Type` bij de *Response Headers*. Waarom moet de server precies dat type sturen (slide 21)?
5. Ga naar **Sources** en klik links op `deel1-wat` › `optellen.wasm`. Chrome toont het binaire bestand weer als tekst. Vergelijk met `optellen.wat`: **Noteer** wat er ontbreekt.

## 1.3 Types: voorspellen en testen (4 min)

`main.js` zet twee functies klaar voor de console:
- `add`: de Wasm-functie uit `optellen.wat`;
- `jsAdd`: dezelfde optelling in JavaScript, `(a, b) => a + b`.

Vul eerst de kolom *Voorspelling* in. Typ daarna elke aanroep in de console, met `add` en met `jsAdd`.

| Aanroep | Voorspelling `add` | Resultaat `add` | Resultaat `jsAdd` |
|---|---|---|---|
| `add(2.9, 3.9)` | | | |
| `add("2", "3")` | | | |
| `add("hallo", 3)` | | | |
| `add(2147483647, 1)` | | | |

**Noteer** in één zin per rij wat de Wasm-functie met de waarde deed. Kijk naar de types in `optellen.wat` en op slide 17.

## Bonus: zelf een functie schrijven

Alleen als je tijd over hebt. Voeg aan `optellen.wat` een functie `$maal` toe die twee `i32`'s vermenigvuldigt (`i32.mul`) en exporteer ze als `"maal"`. Bouw opnieuw met `npm run wat`, herlaad en test met `wasm.maal(6, 7)` in de console. Hoeveel bytes groeide het bestand?

## Reflectievragen (2 min)

1. **Voorspelbaar.** Bij `add` staan de types in het bestand, bij `jsAdd` niet. Wat betekent dat voor de JIT-compiler, die bij `jsAdd` moet raden en zich kan vergissen (slide 13–14, 17)? Gebruik wat je in 1.3 zag.
2. **Leesbaar.** Welk ontwerpdoel van slide 5 zag je in het tabblad Sources? Waarom ontbraken de namen `$a`, `$b`, `$sum` en het commentaar, terwijl `add` en `math.callback` er wel stonden?
