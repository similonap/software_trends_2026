"""Spreekt script.md in met ElevenLabs (stem Andie), één mp3 per slide in audio/.

Gebruik:
  python3 spreek.py                 enkel nieuwe of gewijzigde slides inspreken
  python3 spreek.py --droog         toon wat er zou gebeuren en hoeveel tekens dat kost
  python3 spreek.py --opnieuw ID..  spreek deze slides opnieuw in, ook als de tekst niet veranderde
  python3 spreek.py --snelheid 0.95 spreeksnelheid voor de slides die nu ingesproken worden (0.7 tot 1.2)

Nodig: de elevenlabs CLI, ingelogd (elevenlabs auth login).
"""
import argparse, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HIER = os.path.dirname(os.path.abspath(__file__))
SLIDES = os.path.join(os.path.dirname(HIER), 'slides')
VOICE_ID = '8OezxDDjGa2d9W45o5Qs'  # Andie
MODEL = 'eleven_v4'


def pad(*delen):
    return os.path.join(HIER, *delen)


def lees_script():
    tekst = open(pad('script.md'), encoding='utf-8').read()
    S = {}
    for blok in re.split(r'^## ', tekst, flags=re.M)[1:]:
        kop, _, rest = blok.partition('\n')
        sid = kop.split('|')[0].strip()
        alineas = [' '.join(a.split()) for a in re.split(r'\n\s*\n', rest) if a.strip()]
        S[sid] = '\n\n'.join(alineas)
    return S


def inspreken(sid, S, order, snelheid):
    i = order.index(sid)
    mp3 = pad('audio', f'{sid}.mp3')
    tmp = mp3 + '.tmp.mp3'
    args = ['elevenlabs', 'text-to-speech', 'convert', '--voice-id', VOICE_ID, '--model-id', MODEL,
            '--language-code', 'nl', '--output-format', 'mp3_44100_128', '--text', S[sid], '-o', tmp]
    if i > 0: args += ['--previous-text', S[order[i - 1]].split('\n\n')[-1]]
    if i < len(order) - 1: args += ['--next-text', S[order[i + 1]].split('\n\n')[0]]
    if snelheid != 1.0: args += ['--voice-settings.speed', str(snelheid)]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(tmp):
        return sid, 'FOUT ' + (r.stderr or r.stdout)[-300:]
    os.replace(tmp, mp3)
    open(pad('audio', f'{sid}.txt'), 'w', encoding='utf-8').write(S[sid])
    return sid, 'ingesproken'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--droog', action='store_true')
    ap.add_argument('--opnieuw', nargs='*', default=[])
    ap.add_argument('--snelheid', type=float, default=1.0)
    ap.add_argument('--alleen', nargs='*', help='beperk tot deze slide-ids (om eerst te proberen)')
    a = ap.parse_args()

    order = json.load(open(os.path.join(SLIDES, 'deck.json')))['order']
    S = lees_script()
    ontbreekt = [s for s in order if not S.get(s)]
    onbekend = [s for s in a.opnieuw + (a.alleen or []) if s not in order]
    if ontbreekt or onbekend:
        sys.exit(f'Geen spreektekst voor: {ontbreekt or onbekend}. Gebruik de slide-id uit slides/deck.json.')
    extra = [s for s in S if s not in order]
    if extra:
        print('Let op, deze ids staan in script.md maar niet in de deck:', extra)
    os.makedirs(pad('audio'), exist_ok=True)

    def gewijzigd(s):
        txt = pad('audio', f'{s}.txt')
        return not os.path.exists(pad('audio', f'{s}.mp3')) or not os.path.exists(txt) \
            or open(txt, encoding='utf-8').read() != S[s]
    te_doen = [s for s in order if (s in a.opnieuw or gewijzigd(s)) and (not a.alleen or s in a.alleen)]
    tekens = sum(len(S[s]) for s in te_doen)
    print(f'In te spreken: {len(te_doen)} slides, {tekens:,} tekens'.replace(',', '.'))
    if a.droog or not te_doen:
        return

    def toon(resultaten):
        for sid, status in resultaten:
            print(f'  {sid}: {status}', flush=True)
            if status.startswith('FOUT'):
                sys.exit('Gestopt: inspreken mislukt. Bij een 401: elevenlabs auth login')
    # De eerste opname apart: gelijktijdige calls vernieuwen anders allemaal tegelijk het
    # login-token, en dan maakt ElevenLabs de sessie ongeldig.
    toon([inspreken(s, S, order, a.snelheid) for s in te_doen[:1]])
    with ThreadPoolExecutor(4) as ex:
        toon(ex.map(lambda s: inspreken(s, S, order, a.snelheid), te_doen[1:]))


if __name__ == '__main__':
    main()
