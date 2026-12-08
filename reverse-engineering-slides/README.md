# Reverse engineering: van machinecode naar betekenis

Lesmateriaal voor het vak Software Trends (academiejaar 2026–2027), in dezelfde stijl als de GraphQL- en WebAssembly-slides. Stand van zaken: 5 december 2026.

Dit is de **vereenvoudigde versie** (77 slides) voor derdejaarsstudenten zonder voorkennis van native code en tooling: geen uitleg over assembly, registers of compilerstappen, wel de begrippen en de belangrijkste tools, met cases uit games en Adobe. De uitgebreide versie (108 slides, met assembly, REA in detail en een technisch GTA VI-blok) staat in commit `f6e9044`.

| Bestand | Wat |
|---|---|
| `cursustekst.md` | De cursustekst bij de vereenvoudigde versie: leerdoelen, lesplan (± 145 minuten), alle onderwerpen in leesbare vorm, begrippenlijst, bronnen. Examenstof zijn de slides met *Kernbegrip* |
| `presentatie/presentatie.html` | De 77 slides met sprekersnotities in één bestand. Open in Chrome; **N** opent het notitievenster (toetsen: zie `presentatie/README.md`) |
| `sprekersnotities.md` | Dezelfde spreektekst per slide als tekstdocument (± 8.900 woorden): een ingekorte versie van de ingesproken tekst in `ingesproken/script.md` |
| `slides/*.html`, `slides/deck.json` | De slides afzonderlijk (1920×1080) |
| `ingesproken-reverse-engineering-2026.mp4` | Ingesproken versie van de 77 slides (± 2 uur, stem Andie via ElevenLabs, gemonteerd met HyperFrames), met uitgebreidere uitleg voor **tweedejaarsstudenten**. Niet in git; opnieuw maken: zie `ingesproken/README.md` |
| `ingesproken-script-120min.md` | De spreektekst van de video met tijdstippen per slide (gegenereerd) |
| `ingesproken/` | Bron van de video: `script.md` (spreektekst), `spreek.py` (ElevenLabs), `bouw_video.py` (HyperFrames-project) |
| `presentatie/kort.md` | Korte bullets voor de "Kort"-modus van de notities (gegenereerd) |
| `bron/` | Generator: pas `inhoud_a.py` (intro, Rust, wat is RE, waarom moeilijk), `inhoud_b.py` (bescherming, praktijk GTA VI, gereedschap, praktijk Adobe), `inhoud_c.py` (trend 1: AI-agents en REA; trend 2: black-box, clean room, PhotoCraft, de Rust-ironie) of `inhoud_d.py` (recht, begrippen, conclusie) aan; afbeeldingen staan in `bron/media/`. Draai `python3 bouw.py` en daarna `python3 maak.py` in `presentatie/` |
| `bron/voorbeelden/` | Het kortingsprogramma in C, Rust, Java, C# en Python. `./meet.sh <uitvoermap>` bouwt de C- en Rust-versies en herhaalt de meting (macOS) |

Let op: `kort.md`, `sprekersnotities.md` en `slides/` worden door `bouw.py` overschreven. Pas de tekst dus aan in `bron/`.

Elk codeblok in de presentatie heeft een kopieerknop. `python3 bron/test_code.py` (na `bouw.py`) haalt alle code uit de slides en de cursustekst zoals je ze kopieert, en compileert en voert ze uit.
