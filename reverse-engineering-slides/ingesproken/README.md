# Ingesproken presentatie (± 2 uur): bron

Alles om `../ingesproken-reverse-engineering-2026.mp4` opnieuw te maken. De spreektekst is herschreven voor **tweedejaarsstudenten** Toegepaste Informatica: meer uitleg bij machinecode, compilers en geheugen dan in de sprekersnotities van de slides.

| Map of bestand | Wat |
|---|---|
| `script.md` | Spreektekst per slide (`## slide-id | titel`). **Dit pas je aan.** |
| `audio/` | Ingesproken mp3 per slide, met de tekst waarmee hij gemaakt is (`.txt`). Opnieuw maken kost ElevenLabs-credits; staat niet in git. |
| `spreek.py` | Spreekt nieuwe of gewijzigde slides in met ElevenLabs (stem Andie, model eleven_v4). |
| `bouw_video.py` | Maakt het HyperFrames-project (`index.html`, `compositions/`) uit `../slides/` en `audio/`, en `../ingesproken-script-120min.md` met tijdstippen. |
| `render.py` | Rendert de video in stukken van ± 10 minuten (één render van 2 uur loopt vast) en plakt ze zonder hercodering aan elkaar. |
| `assets/vendor/gsap.min.js` | GSAP, lokaal zodat de render niets van het net haalt. |

De slides zelf komen uit `../slides/` (gemaakt door `../bron/bouw.py`). Elke slide wordt een scène: ze komt binnen met een korte fade, de blokken verschijnen na elkaar, en een dunne rode balk onderaan toont hoever je in de video zit.

## Nodig

`elevenlabs` CLI (ingelogd: `elevenlabs auth login`), `ffmpeg`, Node (voor `npx hyperframes`), Python 3. Op macOS: Arial wordt uit `/System/Library/Fonts` gekopieerd.

## Opnieuw maken

```bash
cd ../bron && python3 bouw.py && cd ../ingesproken   # slides bijwerken (als die veranderden)
python3 spreek.py --droog       # wat moet er (opnieuw) ingesproken worden, en hoeveel tekens?
python3 spreek.py               # inspreken (enkel gewijzigde slides)
python3 bouw_video.py           # HyperFrames-project en script met tijdstippen
npx hyperframes check --json    # controle
npx hyperframes preview         # bekijken en bijsturen
python3 render.py               # rendert in stukken van ± 10 minuten en plakt ze aan elkaar
```

Klinkt een slide slecht maar is de tekst goed? `python3 spreek.py --opnieuw kb-ownership`. Te snel of te traag: `--snelheid 0.95`. Een woord dat verkeerd uitgesproken wordt, schrijf je in `script.md` het snelst fonetisch.
