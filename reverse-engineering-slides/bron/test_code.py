"""Haalt alle code uit de gebouwde slides en de cursustekst, zoals je ze kopieert, en voert ze uit.

Gebruik: python3 bouw.py && python3 test_code.py      (nodig: rustc, clang, node)
"""
import html, json, re, subprocess, sys, tempfile, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERWACHTE_FOUT = {'E0382': 'compile error E0382', 'E0502': '❌ E0502'}
fout = 0


def run(cmd):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True)


def test(naam, taal, src, tmp):
    global fout
    if ' ' in src:
        fout += 1; return print('FOUT harde spatie  ', naam)
    f, uit = tmp / 'p', tmp / 'uit'
    if taal == 'rust' and 'fn main' in src:
        f = tmp / 'p.rs'; f.write_text(src)
        r = run(['rustc', '--edition', '2024', '-A', 'warnings', f, '-o', uit])
        code = next((c for c, m in VERWACHTE_FOUT.items() if m in src), None)
        ok = (r.returncode != 0 and f'error[{code}]' in r.stderr and r.stderr.count('error[') == 1) if code else r.returncode == 0
        res = f'verwachte fout {code}' if code else r.stderr
        if ok and not code:
            u = run([uit]); res = u.stdout
            paniek = 'count() + 4' in src          # panic.rs moet stoppen met exitcode 101
            ok = u.returncode == (101 if paniek else 0)
            if paniek: res = 'verwachte panic'; ok = ok and 'the len is 3 but the index is 5' in u.stderr
    elif taal == 'c' and 'int main' in src:
        f = tmp / 'p.c'; f.write_text(src)
        r = run(['clang', '-Wall', '-Werror', f, '-o', uit]); ok = r.returncode == 0
        res = run([uit, '150', 'AP-2026']).stdout if ok else r.stderr
        ok = ok and '35%' in res
    elif taal == 'js':
        f = tmp / 'p.js'; f.write_text(src)
        r = run(['node', f]); ok = r.returncode == 0 and '35' in r.stdout; res = r.stdout + r.stderr
    elif taal == 'json':
        try: json.loads(src); ok, res = True, 'geldige JSON'
        except ValueError as e: ok, res = False, str(e)
    elif 'profile.release' in src:
        tomllib.loads(src); ok, res = True, 'geldige TOML'
    else:
        return print('niet uitvoerbaar    ', naam, '|', src.split('\n')[0][:50])
    fout += not ok
    print('ok  ' if ok else 'FOUT', naam, '|', res.strip().replace('\n', ' / ')[:300])


with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    for sid in json.loads((ROOT / 'slides/deck.json').read_text())['order']:
        h = (ROOT / f'slides/{sid}.html').read_text()
        for m in re.finditer(r'<div data-code="(\w+)"(?: data-kopie="([^"]*)")?[^>]*><pre[^>]*>(.*?)</pre>', h, re.S):
            src = html.unescape(m[2] or re.sub(r'<[^>]+>', '', m[3]))
            test(f'slide {sid}', m[1], src, t)
    for m in re.finditer(r'^```(\w+)\n(.*?)^```', (ROOT / 'cursustekst.md').read_text(), re.S | re.M):
        test('cursustekst', m[1], m[2], t)
sys.exit(f'{fout} fout(en)' if fout else 0)
