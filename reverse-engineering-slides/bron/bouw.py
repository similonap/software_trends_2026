"""Genereert slides/*.html, slides/deck.json, presentatie/kort.md en sprekersnotities.md uit inhoud_a.py tot inhoud_d.py.

Gebruik:  python3 bouw.py        (daarna: cd ../presentatie && python3 maak.py)
"""
import html, json, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
from inhoud_a import A
from inhoud_b import B
from inhoud_c import C
from inhoud_d import D

ROOT = os.path.join(HIER, '..')
SL = os.path.join(ROOT, 'slides')
os.makedirs(SL, exist_ok=True)
os.makedirs(os.path.join(ROOT, 'presentatie'), exist_ok=True)

ALLE = A + B
for na_id, cs in C + D:  # cases en trend 3 invoegen direct na hun ankerslide
    pos = [s['id'] for s in ALLE].index(na_id)
    ALLE.insert(pos + 1, cs)
ids = [s['id'] for s in ALLE]
assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]

NR = '<p style="position:absolute;right:128px;bottom:48px;width:80px;text-align:right;font-size:24px;color:#7F7F7F">{}</p>'
NRR = '<p style="position:absolute;right:128px;bottom:48px;width:80px;text-align:right;font-size:24px;color:#F4CCCC">{}</p>'

for i, s in enumerate(ALLE, 1):
    h = s['html'].replace('@@NR@@', NR.format(i)).replace('@@NRR@@', NRR.format(i))
    open(os.path.join(SL, s['id'] + '.html'), 'w', encoding='utf-8').write(h + '\n')

secties = {
    's0': ('Intro en het lopende voorbeeld', 'cover'),
    's1': ('De basis van Rust', 'div-rust'),
    's2': ('Wat is reverse engineering?', 'div-re'),
    's3': ('De moeilijkheden', 'div-moeilijk'),
    's4': ('Gemakkelijke en moeilijke talen', 'div-talen'),
    's5': ('Wat kan je ertegen doen?', 'div-verdediging'),
    's6': ('Waarom is het zo moeilijk tegen te gaan?', 'div-waarom'),
    's6b': ('Praktijk: GTA VI, een console-exclusive op pc?', 'div-gta'),
    's7': ('De klassieke tooling', 'div-tools'),
    's7b': ('Praktijk: Adobe-software die blijft leven', 'div-adobe'),
    's8': ('Trend 1: REA, reverse engineer anything', 'div-rea'),
    's9': ('Trend 2: AI-agents als reverse engineers', 'div-ai'),
    's9b': ('Trend 3: black-box reverse engineering met AI', 'div-blackbox'),
    's10': ('Wet, ethiek, begrippenlijst en conclusie', 'kb-recht'),
}
deck = {'v': 4, 'title': 'Reverse engineering: van machinecode naar betekenis', 'order': ids,
        'sections': {k: {'description': d, 'start': st} for k, (d, st) in secties.items()},
        'faces': {'questrial': {'family': 'Questrial', 'href': 'https://fonts.googleapis.com/css2?family=Questrial&display=swap'},
                  'source-code-pro': {'family': 'Source Code Pro', 'href': 'https://fonts.googleapis.com/css2?family=Source+Code+Pro:wght@400;600&display=swap'}},
        'designSystems': []}
json.dump(deck, open(os.path.join(SL, 'deck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

# korte notities
k = ['# Korte sprekersnotities', '',
     'Per slide de bullets voor de "Kort"-modus van de presentatie. Pas gerust aan en draai daarna `python3 maak.py`.',
     'Een bullet die begint met "→ " is de overgang naar de volgende slide; "Examen: " wordt geel gemarkeerd.', '']
for i, s in enumerate(ALLE, 1):
    k.append(f'## {s["id"]} | {i}. {s["titel"]}')
    k.append('')
    k += [f'- {b}' for b in s['kort']]
    k.append('')
open(os.path.join(ROOT, 'presentatie', 'kort.md'), 'w', encoding='utf-8').write('\n'.join(k))

# volledige begeleidende tekst (sprekersnotities) als markdown
woorden = 0
m = ['# Begeleidende tekst bij de slides: reverse engineering', '',
     '**Software Trends (AP Hogeschool, Toegepaste Informatica)** · stand van zaken: november 2026', '',
     'Deze tekst staat per slide uitgeschreven als spreektekst. Dezelfde tekst staat in de sprekersnotities van het slide-deck (`presentatie/presentatie.html`, druk op N).', '',
     'Per slide staan eerst de slidetitel en daaronder de spreektekst. Slides met *Kernbegrip* zijn examenstof; de andere slides zijn trendslides met context.', '', '---', '']
delen = {start: titel for titel, start in secties.values()}
for i, s in enumerate(ALLE, 1):
    if s['id'] in delen:
        m += [f'## {delen[s["id"]]}', '']
    t = html.unescape(re.search(r'<aside>(.*?)</aside>', s['html'], flags=re.S).group(1)).strip()
    woorden += len(t.split())
    kern = ' *(Kernbegrip)*' if 'Kernbegrip</p>' in s['html'] else ''
    c = re.search(r'>CASE · ([^<]+)</p>', s['html'])
    if c:
        kern = f' *(Case: {html.unescape(c.group(1)).capitalize()})*'
    m += [f'### Slide {i}: {s["titel"]}{kern}', '', t, '']
open(os.path.join(ROOT, 'sprekersnotities.md'), 'w', encoding='utf-8').write('\n'.join(m))
print(f'{len(ALLE)} slides, {woorden} woorden spreektekst')
