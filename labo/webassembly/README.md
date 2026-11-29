# Labo: WebAssembly in de browser en daarbuiten

Software Trends · WebAssembly: van browsertruc tot universele runtime (2026–2027) · **60 minuten**

In de les zag je dat WebAssembly een compilatiedoel is: snel bij rekenwerk, met JavaScript als tussenpersoon, en veilig door een sandbox die standaard niets toelaat. In dit labo test je die drie beweringen zelf. Je bouwt een module met de hand, je meet wanneer Wasm sneller is dan JavaScript (en wanneer niet), en je zet een WebAssembly-programma in een sandbox.

De code staat klaar. Je schrijft zelf maar een paar regels: het werk zit in voorspellen, meten en verklaren. Een coding agent heb je niet nodig.

## Planning

| Tijd | Onderdeel | Theorie (slides) |
|---|---|---|
| 0–3 | Start: `npm start`, verslag openen | |
| 3–15 | [Deel 1: een module met de hand](deel1-wat/OPDRACHT.md) | 5, 13–14, 17, 20–21 |
| 15–33 | [Deel 2: wanneer is Wasm sneller?](deel2-assemblyscript/OPDRACHT.md) | 13–14, 17, 27–29, 43, 46 |
| 33–50 | [Deel 3: de sandbox en WASI](deel3-wasi/OPDRACHT.md) | 51, 54, 58–60, 63 |
| 50–60 | Afsluitende reflectie (onderaan dit document) | 30, 58–63 |

Elke opdracht vermeldt hoeveel tijd je ervoor hebt. Loop je achter op het schema? Sla dan de bonusopdrachten over, niet de reflectievragen.

## Vooraf (thuis, ± 10 minuten)

Het labo start met alles geïnstalleerd.

1. Installeer **Node.js 22.12 of nieuwer** (`node -v`) en **Google Chrome**.
2. Haal het labo binnen met `git clone`, of pak de zip uit.
3. Open een terminal in de map `labo/webassembly` en voer uit:
   ```
   npm install
   npm run controle
   ```
   Zie je drie versienummers (Node, `wat2wasm` en `asc`), dan ben je klaar.

Je hebt geen Rust, C-compiler of andere toolchain nodig: alles loopt via npm. Op Windows werk je in **PowerShell of cmd**, niet in Git Bash: Git Bash verandert argumenten die met `/` beginnen in Windows-paden, en dan werkt deel 3 niet.

## Het project

Het hele labo is één project in de map `labo/webassembly`:

| Map | Wat |
|---|---|
| `deel1-wat/` | een module in het tekstformaat `.wat`, en een pagina die ze laadt |
| `deel2-assemblyscript/` | dezelfde functies in AssemblyScript en in JavaScript, en een pagina die ze meet |
| `deel3-wasi/` | een WebAssembly-programma dat bestanden wil lezen, en de runtime die beslist of het mag |
| `server.mjs` | een kleine webserver voor deel 1 en 2 |

Je werkt met **twee terminals**, allebei in `labo/webassembly`:

- **Terminal 1:** `npm start`. Laat die het hele labo draaien. De pagina's staan op http://localhost:8080/. Is poort 8080 bezet, gebruik dan `npm start -- 8081` (en poort 8081 in de links).
- **Terminal 2:** de andere commando's (`npm run wat`, `npm run asc`, `npm run wasi`, ...).

## Voorspellen, testen, verklaren

Bij elke opdracht werk je in drie stappen:

1. **Voorspellen**: schrijf op wat je verwacht, vóór je iets uitvoert.
2. **Testen**: voer het uit en noteer wat je ziet.
3. **Verklaren**: leg het verschil uit met de begrippen uit de theorie.

Alles wat je moet opschrijven, staat aangeduid met **Noteer**. Elk deel eindigt met twee **reflectievragen**: daar koppel je je resultaten aan de theorie, en dat is het belangrijkste deel van je verslag. Een goed antwoord gebruikt de juiste begrippen en verwijst naar iets wat je zelf gemeten of gezien hebt. Een paar zinnen volstaan.

Gebruik [`verslag-sjabloon.md`](verslag-sjabloon.md) als start voor je verslag.

Gebruik je toch een coding agent? Dat mag, maar laat hem geen voorspellingen of reflecties schrijven: daar gaat het labo over. De regels voor de agent staan in [`AGENTS.md`](AGENTS.md).

## Indienen

Dien enkel je verslag in (PDF of Markdown). De paar regels code die je zelf schreef, plak je in het verslag.

## Afsluitende reflectie (10 minuten)

Beantwoord elke vraag in maximaal acht regels.

**A. Vervangt Wasm JavaScript?** Op slide 30 staat: *"Zal WebAssembly JavaScript vervangen? Waarschijnlijk niet."* Onderbouw dat met minstens twee dingen die je zelf zag in deel 1 en 2.

**B. Code van anderen draaien.** Een collega wil in jullie toepassing plug-ins van klanten laten draaien, of tools van een AI-agent. Wat raad je aan, en waarom? Wat lost een Wasm-sandbox niet op? Gebruik deel 3 en slides 58–63.
