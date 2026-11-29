import * as wasm from './build/rekenen.js'; // gemaakt door npm run asc
import * as js from './rekenen-js.js';

const AANTAL_RUNS = 5;
const AANTAL_WOORDEN = 500_000;
const COLLATZ_N = 300_000; // bonus 2: probeer 100_000

// 2.2: drie soorten rekenwerk, telkens dezelfde code in JavaScript en in Wasm.
const REKENWERK = [
  ['fib(35)', 'veel functieaanroepen (slide 28)', (m) => m.fib(35)],
  [`collatz(${COLLATZ_N})`, 'grote gehele getallen', (m) => m.collatz(COLLATZ_N)],
  ['mandelbrot(600)', 'kommagetallen', (m) => m.mandelbrot(600)],
];

const woorden = js.maakWoorden(AANTAL_WOORDEN);

// ---------------------------------------------------------------------------
// 2.3 C: tel de klinkers met Wasm, maar steek maar één keer over:
//        roep wasm.telKlinkers één keer aan, met alle woorden samen in één tekst.
//        Vervang de regel met TODO door jouw code.
// ---------------------------------------------------------------------------
function variantC(woorden) {
  return wasm.telKlinkers(woorden.join(' '));
}

// Variant A: JavaScript, één aanroep per woord.
function variantA(woorden) {
  let aantal = 0;
  for (const woord of woorden) aantal += js.telKlinkers(woord);
  return aantal;
}

// Variant B: Wasm, één aanroep per woord. Elke aanroep steekt over van JS naar Wasm.
function variantB(woorden) {
  let aantal = 0;
  for (const woord of woorden) aantal += wasm.telKlinkers(woord);
  return aantal;
}

// ---------------------------------------------------------------------------
// Meten en tonen. Hieronder hoef je niets te wijzigen.
// ---------------------------------------------------------------------------

function meet(functie) {
  const start = performance.now();
  const resultaat = functie();
  return { ms: performance.now() - start, resultaat };
}

const mediaan = (getallen) => [...getallen].sort((a, b) => a - b)[Math.floor(getallen.length / 2)];
const ms = (getal) => `${getal.toFixed(1)} ms`;
const getal = (n) => n.toLocaleString('nl-BE');
const pauze = () => new Promise((klaar) => setTimeout(klaar, 50)); // laat de browser de tabel tekenen

async function meetRekenwerk() {
  const tabel = document.querySelector('#rekenwerk-tabel tbody');
  tabel.innerHTML = '';

  for (const [naam, soort, functie] of REKENWERK) {
    const tijden = { js: [], wasm: [] };
    for (let run = 1; run <= AANTAL_RUNS; run++) {
      // Afwisselend JS en Wasm, zodat beide dezelfde omstandigheden krijgen.
      tijden.js.push(meet(() => functie(js)).ms);
      await pauze();
      tijden.wasm.push(meet(() => functie(wasm)).ms);
      await pauze();
    }
    const mJs = mediaan(tijden.js);
    const mWasm = mediaan(tijden.wasm);
    tabel.insertAdjacentHTML(
      'beforeend',
      `<tr><td>${naam}</td><td>${soort}</td><td>${ms(mJs)}</td><td>${ms(mWasm)}</td>` +
        `<td>${(mJs / mWasm).toFixed(1).replace('.', ',')}×</td></tr>`,
    );
    console.log(`${naam}  JS: ${tijden.js.map(ms).join(', ')}`);
    console.log(`${naam}  Wasm: ${tijden.wasm.map(ms).join(', ')}`);
  }
}

async function meetKlinkers() {
  const tabel = document.querySelector('#klinkers-tabel tbody');
  tabel.innerHTML = '';
  const varianten = [
    ['A', 'JavaScript, per woord', 0, variantA],
    ['B', 'Wasm, per woord', AANTAL_WOORDEN, variantB],
    ['C', 'Wasm, één keer met alle woorden samen', 1, variantC],
  ];
  const resultaten = [];

  for (const [letter, omschrijving, oversteken, functie] of varianten) {
    const tijden = [];
    let resultaat;
    for (let run = 1; run <= AANTAL_RUNS; run++) {
      const meting = meet(() => functie(woorden));
      tijden.push(meting.ms);
      resultaat = meting.resultaat;
      await pauze();
    }
    resultaten.push(resultaat);
    const nogNiet = resultaat === 0 ? ' <span class="fout">(nog niet ingevuld?)</span>' : '';
    tabel.insertAdjacentHTML(
      'beforeend',
      `<tr><td>${letter}</td><td>${omschrijving}</td><td>${getal(oversteken)}</td>` +
        `<td>${ms(mediaan(tijden))}</td><td>${getal(resultaat)}${nogNiet}</td></tr>`,
    );
    console.log(`Klinkers ${letter} (${omschrijving}): ${tijden.map(ms).join(', ')}`);
  }

  const allemaalGelijk = resultaten.every((r) => r === resultaten[0]);
  document.querySelector('#klinkers-controle').textContent = allemaalGelijk
    ? 'De drie varianten tellen evenveel klinkers.'
    : 'Let op: de varianten tellen niet evenveel klinkers.';
}

function knop(id, actie) {
  const element = document.querySelector(id);
  element.addEventListener('click', async () => {
    element.disabled = true;
    try {
      await actie();
    } finally {
      element.disabled = false;
    }
  });
  element.disabled = false;
}

knop('#rekenwerk-knop', meetRekenwerk);
knop('#klinkers-knop', meetKlinkers);
const melding = document.querySelector('#melding');
melding.textContent = 'De module is geladen.';
melding.classList.remove('fout');
