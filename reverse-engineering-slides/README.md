# Reverse engineering: van machinecode naar betekenis

Lesmateriaal voor het vak Software Trends (academiejaar 2026–2027), in dezelfde stijl als de GraphQL- en WebAssembly-slides. Stand van zaken: 30 november 2026 (cases: 4 december 2026; trend 3 en GTA VI: 5 december 2026).

| Bestand | Wat |
|---|---|
| `cursustekst.md` | De cursustekst (leerstof): leerdoelen, lesplan, alle onderwerpen, begrippenlijst, bronnen |
| `presentatie/presentatie.html` | De 108 slides met sprekersnotities in één bestand. Open in Chrome; **N** opent het notitievenster (toetsen: zie `presentatie/README.md`) |
| `sprekersnotities.md` | Dezelfde spreektekst per slide als tekstdocument (± 22.700 woorden) |
| `slides/*.html`, `slides/deck.json` | De slides afzonderlijk (1920×1080) |
| `presentatie/kort.md` | Korte bullets voor de "Kort"-modus van de notities (gegenereerd) |
| `bron/` | Generator: pas `inhoud_a.py` (basis), `inhoud_b.py` (verdediging, tools, REA, AI, recht) `inhoud_c.py` (cases uit games en Adobe, met blauw CASE-label; elke case wordt ingevoegd na de slide die erbij hoort) of `inhoud_d.py` (trend 3: black-box en clean room met PhotoCraft, de Rust-ironie, het praktijkblok GTA VI en de rechtscase over klonen; zelfde invoegmechanisme; afbeeldingen in `bron/media/`) aan, draai `python3 bouw.py` en daarna `python3 maak.py` in `presentatie/` |
| `bron/voorbeelden/` | Het kortingsprogramma in C, Rust, Java, C# en Python. `./meet.sh <uitvoermap>` bouwt de C- en Rust-versies en herhaalt de meting (macOS) |

Let op: `kort.md`, `sprekersnotities.md` en `slides/` worden door `bouw.py` overschreven. Pas de tekst dus aan in `bron/`.

Elk codeblok in de presentatie heeft een kopieerknop. `python3 bron/test_code.py` (na `bouw.py`) haalt alle code uit de slides en de cursustekst zoals je ze kopieert, en compileert en voert ze uit.
