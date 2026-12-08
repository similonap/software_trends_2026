"""Bouwt het HyperFrames-project voor de ingesproken presentatie.

Invoer:
  ../slides/deck.json, ../slides/<id>.html   (gegenereerd door bron/bouw.py)
  script.md                                   (spreektekst per slide)
  audio/<id>.mp3                              (gemaakt door spreek.py; optioneel)

Uitvoer:
  index.html, compositions/<id>.html, assets/fonts/   (het HyperFrames-project)
  ../ingesproken-script-120min.md                       (spreektekst met tijdstippen)

Zonder audio schat het script de duur (150 woorden per minuut), zodat je het
project al kan bekijken voor de stem is opgenomen.
"""
import html, json, os, re, shutil, subprocess, sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spreek import lees_script  # noqa: E402

HIER = Path(__file__).resolve().parent
SLIDES = HIER.parent / 'slides'
FONTS_BRON = HIER.parent / 'presentatie' / 'fonts'
SCRIPT_MD = HIER.parent / 'ingesproken-script-120min.md'

VOOR = 0.7      # stilte voor de stem begint (s)
NA = 1.0        # stilte na de stem (s)
WPM = 150


def duur_audio(pad):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                          '-of', 'default=nw=1:nk=1', str(pad)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def fonts():
    doel = HIER / 'assets' / 'fonts'
    doel.mkdir(parents=True, exist_ok=True)
    for f in FONTS_BRON.glob('*.woff2'):
        shutil.copy(f, doel / f.name)
    # Arial van macOS, enkel voor de lokale render (staat niet in git)
    for naam, doelnaam in [('Arial.ttf', 'DeckSans-400.ttf'), ('Arial Bold.ttf', 'DeckSans-700.ttf')]:
        shutil.copy(Path('/System/Library/Fonts/Supplemental') / naam, doel / doelnaam)


FONT_CSS = """
@font-face{font-family:'DeckTitel';src:url('assets/fonts/Questrial-400-latin.woff2') format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'DeckTitel';src:url('assets/fonts/Questrial-400-latin-ext.woff2') format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+20A0-20AB,U+20AD-20C4,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:'DeckSans';src:url('assets/fonts/DeckSans-400.ttf') format('truetype');font-weight:400}
@font-face{font-family:'DeckSans';src:url('assets/fonts/DeckSans-700.ttf') format('truetype');font-weight:700}
"""

BASIS_CSS = """
#root{position:absolute;inset:0;background:#FFFFFF}
#root *{margin:0;box-sizing:border-box}
#root section{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:hidden}
#root ul,#root ol{padding-left:1.15em}
#root x-shape{display:block}
#root aside{display:none}
#root table{border-collapse:collapse}
#root td,#root th{border:1px solid #BFBFBF;padding:.35em .6em;vertical-align:top}
#root x-shape[kind=arrow-right]{clip-path:polygon(0 30%,60% 30%,60% 0,100% 50%,60% 100%,60% 70%,0 70%)}
#root x-shape[kind=arrow-down]{clip-path:polygon(30% 0,70% 0,70% 60%,100% 60%,50% 100%,0 60%,30% 60%)}
"""


def slide_html(sid):
    h = (SLIDES / f'{sid}.html').read_text()
    h = re.sub(r'<aside.*?</aside>', '', h, flags=re.S)
    h = h.replace(f'<section id="{sid}"', f'<section id="sl-{sid}" data-hold', 1)
    h = h.replace("Questrial, 'Century Gothic', Arial, sans-serif", "DeckTitel, sans-serif")
    h = h.replace("Arial, Helvetica, sans-serif", "DeckSans, sans-serif").replace("font-family:Arial", "font-family:DeckSans")
    return h


def titel(sid):
    h = (SLIDES / f'{sid}.html').read_text()
    m = re.search(r'<h[12][^>]*>(.*?)</h[12]>', h, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', m.group(1).replace('<br>', ' '))).strip() if m else sid


def scene(sid, duur, eerste=False):
    animeer = 'false' if eerste else 'true'  # de eerste slide staat er meteen (thumbnail)
    return f"""<template>
  <style>
{FONT_CSS}{BASIS_CSS}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080">
{slide_html(sid)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    const sec = document.querySelector('[data-composition-id="{sid}"] #sl-{sid}');
    if ({animeer}) {{
      tl.fromTo(sec, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45, ease: 'power1.out' }}, 0);
      Array.from(sec.children).forEach((el, i) => {{
        tl.fromTo(el, {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: 'power2.out' }}, 0.15 + i * 0.22);
      }});
    }}
    tl.to({{}}, {{ duration: {duur:.3f} }}, 0);
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""


def main():
    order = json.loads((SLIDES / 'deck.json').read_text())['order']
    S = lees_script()
    fonts()
    (HIER / 'compositions').mkdir(exist_ok=True)
    for oud in (HIER / 'compositions').glob('*.html'):
        if oud.stem not in order:
            oud.unlink()
    hosts, audio, t, geschat, md = [], [], 0.0, [], []
    for i, sid in enumerate(order):
        mp3 = HIER / 'audio' / f'{sid}.mp3'
        if mp3.exists():
            spraak = duur_audio(mp3)
        else:
            spraak = max(3.0, len(S.get(sid, '').split()) / WPM * 60)
            geschat.append(sid)
        duur = round(VOOR + spraak + NA, 3)
        (HIER / 'compositions' / f'{sid}.html').write_text(scene(sid, duur, eerste=(i == 0)))
        hosts.append(f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                     f'data-start="{t:.3f}" data-duration="{duur:.3f}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="1920" data-height="1080"></div>')
        if mp3.exists():
            audio.append(f'      <audio id="a-{sid}" class="clip" src="audio/{sid}.mp3" data-start="{t + VOOR:.3f}" '
                         f'data-duration="{spraak:.3f}" data-track-index="2" data-volume="1"></audio>')
        md.append(f'\n## {int(t // 3600)}:{int(t % 3600 // 60):02d}:{int(t % 60):02d} – Slide {i + 1}: {titel(sid)}\n\n{S.get(sid, "")}\n')
        t += duur
    totaal = round(t, 3)
    (HIER / 'index.html').write_text(f"""<!doctype html>
<html>
  <head><meta charset="utf-8"><title>Reverse engineering 2026: ingesproken presentatie</title>
  <style>
    #main-voortgang{{position:absolute;left:0;bottom:0;width:1920px;height:6px;background:#C00000;opacity:.55;transform-origin:0 50%;z-index:10}}
  </style>
  </head>
  <body>
    <script src="assets/vendor/gsap.min.js"></script>
    <div id="main" data-composition-id="main" data-start="0" data-duration="{totaal}" data-width="1920" data-height="1080" data-fps="30" style="position:relative;width:1920px;height:1080px;background:#FFFFFF;overflow:hidden">
{chr(10).join(hosts)}
{chr(10).join(audio)}
      <div id="main-voortgang" class="clip" data-start="0" data-duration="{totaal}" data-track-index="3" data-layout-ignore></div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo('#main-voortgang', {{ scaleX: 0 }}, {{ scaleX: 1, duration: {totaal}, ease: 'none' }}, 0);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")
    kop = ['# Ingesproken versie (ongeveer 2 uur)\n',
           'Spreektekst voor tweedejaarsstudenten Toegepaste Informatica, ingesproken met ElevenLabs '
           '(model eleven_v4, stem Andie) en gemonteerd met HyperFrames. Video: `ingesproken-reverse-engineering-2026.mp4`. '
           'Bron: `ingesproken/script.md`; dit bestand wordt gegenereerd door `ingesproken/bouw_video.py`.\n']
    if not geschat:
        SCRIPT_MD.write_text(''.join(kop + md), encoding='utf-8')
    print(f'{len(order)} slides, {int(totaal // 3600)}:{int(totaal % 3600 // 60):02d}:{int(totaal % 60):02d}'
          + (f'; {len(geschat)} zonder audio (duur geschat)' if geschat else ''))


if __name__ == '__main__':
    main()
