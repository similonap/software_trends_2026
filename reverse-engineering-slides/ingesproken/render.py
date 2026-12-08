"""Rendert de video in stukken van ± 10 minuten en plakt ze aan elkaar.

Eén render van twee uur in één keer loopt vast (Page.captureScreenshot timed out).
Daarom: stukken die op een slidegrens beginnen en eindigen (daar is het stil),
elk apart gerenderd met HyperFrames, en daarna zonder hercodering samengevoegd.
Een stuk dat al bestaat en bij dezelfde index.html hoort, wordt overgeslagen.

Gebruik:
  python3 bouw_video.py && python3 render.py
"""
import hashlib, json, os, re, subprocess, sys

HIER = os.path.dirname(os.path.abspath(__file__))
UIT = os.path.join(os.path.dirname(HIER), 'ingesproken-reverse-engineering-2026.mp4')
STUK = 600  # seconden, ongeveer


def pad(*d):
    return os.path.join(HIER, *d)


def main():
    index = open(pad('index.html'), encoding='utf-8').read()
    starts = [float(x) for x in re.findall(r'data-composition-src="[^"]+" data-start="([\d.]+)"', index)]
    totaal = float(re.search(r'id="main" data-composition-id="main" data-start="0" data-duration="([\d.]+)"', index).group(1))
    grenzen, laatste = [0.0], 0.0
    for s in starts[1:]:
        if s - laatste >= STUK:
            grenzen.append(s); laatste = s
    grenzen.append(totaal)
    sleutel = hashlib.sha1(index.encode()).hexdigest()[:10]
    os.makedirs(pad('renders'), exist_ok=True)
    stukken = []
    for i, (a, b) in enumerate(zip(grenzen, grenzen[1:])):
        mp4 = pad('renders', f'stuk_{i:02d}_{sleutel}.mp4')
        stukken.append(mp4)
        if os.path.exists(mp4):
            print(f'stuk {i + 1}/{len(grenzen) - 1}: bestaat al'); continue
        print(f'stuk {i + 1}/{len(grenzen) - 1}: {a:.1f}–{b:.1f} s', flush=True)
        tmp = mp4[:-4] + '.tmp.mp4'
        r = subprocess.run(['npx', 'hyperframes', 'render', HIER, '--start', f'{a:.3f}', '--end', f'{b:.3f}',
                            '--quiet', '--skill', 'hyperframes', '-o', tmp], capture_output=True, text=True,
                           # de audiomix van een stuk opent alle mp3's en zit soms > 5 min zonder voortgang
                           env={**os.environ, 'FFMPEG_PROCESS_TIMEOUT_MS': os.environ.get('FFMPEG_PROCESS_TIMEOUT_MS', '2400000')})
        if r.returncode != 0 or not os.path.exists(tmp):
            sys.exit(f'Render van stuk {i + 1} mislukt:\n{(r.stdout + r.stderr)[-1500:]}')
        os.replace(tmp, mp4)
    lijst = pad('renders', 'lijst.txt')
    open(lijst, 'w').write(''.join(f"file '{s}'\n" for s in stukken))
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lijst,
                    '-c', 'copy', '-movflags', '+faststart', UIT], check=True)
    for f in os.listdir(pad('renders')):
        if f.startswith('stuk_') and sleutel not in f:
            os.remove(pad('renders', f))
    print(f'Klaar: {UIT}')


if __name__ == '__main__':
    main()
