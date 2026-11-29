# Deel 3: de sandbox en WASI (17 minuten)

**Theorie:**
- slide 51: WASI en het capability-model
- slide 54: Wasmtime
- slide 58: de sandbox
- slide 59: een sandbox is maar zo sterk als haar runtime
- slide 60: wat de sandbox niet oplost
- slide 63: WebAssembly als sandbox voor AI-agents

## Leerdoelen

- Je kan het capability-model van WASI uitleggen met een eigen voorbeeld.
- Je kan zeggen wat een Wasm-sandbox wel en niet tegenhoudt.

## Het project

In dit deel heb je de browser niet nodig: je werkt in terminal 2, in de map `labo/webassembly`.

| Bestand | Wat |
|---|---|
| `lezer.wasm` | een WebAssembly-programma dat bestanden leest, gecompileerd uit Rust. Het is al gebouwd: je hoeft geen Rust te installeren. |
| `bron/src/main.rs` | de broncode van `lezer.wasm` |
| `start.mjs` | voert `lezer.wasm` uit met de WASI-runtime die in Node ingebouwd is (`node:wasi`). **Hier beslis jij wat het programma mag.** |
| `gewoon.mjs` | hetzelfde programma als gewoon Node-script, zonder Wasm |
| `data/boodschappen.txt` | een gewoon bestand |
| `geheim.txt` | een bestand dat het programma niet mag lezen |

Node toont bij elke start `ExperimentalWarning: WASI is an experimental feature`. Die melding mag je negeren. Op Windows werk je in PowerShell of cmd, niet in Git Bash (zie de README).

## 3.1 Lezen (3 min)

1. Open `bron/src/main.rs`. Je hoeft geen Rust te kennen: het commentaar legt uit wat er gebeurt. Wat probeert het programma met elk bestand dat je meegeeft? Vraagt het ergens om toestemming?
2. Voer `npm run imports` uit. Je ziet alles wat de module **importeert**: dat zijn de enige functies buiten de module die ze kan aanroepen. Ze komen allemaal uit `wasi_snapshot_preview1`, dat is WASI.
   **Noteer** drie imports en waarvoor ze volgens jou dienen. Tip: `path_open`, `fd_read`, `environ_get`.

## 3.2 Zonder toestemming (3 min)

1. Open `start.mjs` en bekijk `preopens`: daar staat nog niets.
2. **Voorspelling:** wat gebeurt er met deze twee bestanden? Beide bestaan op je computer.
   ```
   npm run wasi -- /data/boodschappen.txt deel3-wasi/geheim.txt
   ```
3. Voer het uit. **Noteer** de uitvoer, ook de regel over de omgevingsvariabelen. Waarom zegt het programma dat de bestanden niet bestaan?

## 3.3 Een map meegeven (5 min)

1. Vervang in `start.mjs` de regel met het commentaar `// 3.3: ...` door:
   ```js
   '/data': dataMap,
   ```
   Zo geef je het programma toegang tot de map `deel3-wasi/data`, onder de naam `/data`. Het echte pad op je computer krijgt het programma niet te zien.
2. Vul eerst de kolom *Voorspelling* in, en voer dan uit:
   ```
   npm run wasi -- /data/boodschappen.txt /data/../geheim.txt /etc/passwd
   ```
3. **Noteer** per bestand of het lukte, en anders welke fout het programma kreeg:

| Bestand | Voorspelling | Resultaat |
|---|---|---|
| `/data/boodschappen.txt` | | |
| `/data/../geheim.txt` | | |
| `/etc/passwd` | | |

## 3.4 Zonder sandbox (2 min)

Voer hetzelfde programma uit als gewoon Node-script:

```
npm run gewoon -- deel3-wasi/geheim.txt
```

**Noteer** wat er gebeurt, en hoeveel omgevingsvariabelen dit programma ziet.

## Bonus: een omgevingsvariabele meegeven

Alleen als je tijd over hebt. Het programma zoekt ook een omgevingsvariabele `API_SLEUTEL`. Geef in `start.mjs` bij `env` een waarde mee, bv. `env: { API_SLEUTEL: 'test-123' }`, en voer `npm run wasi` opnieuw uit. Hoeveel omgevingsvariabelen ziet het programma nu?

## Reflectievragen (4 min)

1. **Standaard niets.** Leg met je resultaten uit 3.2 tot 3.4 uit wat het capability-model is (slide 51, 58). Wie besliste wat het programma mocht: het programma zelf of `start.mjs`? Waarom lukte `/data/../geheim.txt` niet, terwijl het bestand gewoon naast de map `data` staat?
2. **Zo sterk als de runtime.** De documentatie van Node zegt over `node:wasi`: *"do not rely on it to run untrusted code"*. Wat betekent dat, samen met slide 59? Welke runtime zou je kiezen om tools van een AI-agent veilig te draaien (slide 54, 63)?
