// Dezelfde functies als in assembly/rekenen.ts, maar in gewoon JavaScript.

// Veel functieaanroepen: de recursieve Fibonacci van slide 28.
export function fib(n) {
  if (n === 1) return 1;
  if (n === 2) return 1;
  return fib(n - 1) + fib(n - 2);
}

// Grote gehele getallen: de langste Collatz-reeks voor alle startgetallen kleiner dan n.
export function collatz(n) {
  let langste = 0;
  for (let start = 1; start < n; start++) {
    let x = start;
    let stappen = 0;
    while (x !== 1) {
      x = x % 2 === 1 ? 3 * x + 1 : x / 2;
      stappen++;
    }
    if (stappen > langste) langste = stappen;
  }
  return langste;
}

// Kommagetallen: punten in de Mandelbrotverzameling.
export function mandelbrot(breedte) {
  let binnen = 0;
  for (let py = 0; py < breedte; py++) {
    for (let px = 0; px < breedte; px++) {
      const cx = (px / breedte) * 3.0 - 2.0;
      const cy = (py / breedte) * 2.0 - 1.0;
      let x = 0.0;
      let y = 0.0;
      let i = 0;
      while (i < 200 && x * x + y * y < 4.0) {
        const t = x * x - y * y + cx;
        y = 2.0 * x * y + cy;
        x = t;
        i++;
      }
      if (i === 200) binnen++;
    }
  }
  return binnen;
}

// Tekst: telt de klinkers (a, e, i, o, u).
export function telKlinkers(tekst) {
  let aantal = 0;
  for (let i = 0; i < tekst.length; i++) {
    const c = tekst.charCodeAt(i);
    if (c === 97 || c === 101 || c === 105 || c === 111 || c === 117) aantal++;
  }
  return aantal;
}

// Maakt een lijst korte verzonnen woorden ("kelomi", "stapre", ...).
// Altijd dezelfde lijst, zodat iedereen hetzelfde meet.
export function maakWoorden(aantal) {
  const lettergrepen = ['ba', 'ke', 'lo', 'mi', 'tu', 'sta', 'pre', 'gro', 'dri', 'vu', 'ne', 'kla'];
  let zaad = 12345;
  const willekeurig = () => (zaad = (zaad * 1103515245 + 12345) % 2147483648) / 2147483648;
  const woorden = [];
  for (let i = 0; i < aantal; i++) {
    let woord = '';
    const lengte = 2 + Math.floor(willekeurig() * 3);
    for (let j = 0; j < lengte; j++) woord += lettergrepen[Math.floor(willekeurig() * lettergrepen.length)];
    woorden.push(woord);
  }
  return woorden;
}
