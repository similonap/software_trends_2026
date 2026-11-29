// AssemblyScript: TypeScript-syntax, maar met echte types.
// i32 = geheel getal van 32 bit, i64 = geheel getal van 64 bit, f64 = kommagetal van 64 bit.

// Veel functieaanroepen: de recursieve Fibonacci van slide 28.
export function fib(n: i32): i32 {
  if (n == 1) return 1;
  if (n == 2) return 1;
  return fib(n - 1) + fib(n - 2);
}

// Grote gehele getallen: de langste Collatz-reeks voor alle startgetallen kleiner dan n.
// Regel: is x even, deel door 2; is x oneven, neem 3x + 1. Herhaal tot x 1 is.
export function collatz(n: i32): i32 {
  let langste = 0;
  for (let start = 1; start < n; start++) {
    let x: i64 = start;
    let stappen = 0;
    while (x != 1) {
      x = x % 2 == 1 ? 3 * x + 1 : x / 2;
      stappen++;
    }
    if (stappen > langste) langste = stappen;
  }
  return langste;
}

// Kommagetallen: hoeveel punten van een raster van breedte x breedte
// liggen in de Mandelbrotverzameling?
export function mandelbrot(breedte: i32): i32 {
  let binnen = 0;
  for (let py = 0; py < breedte; py++) {
    for (let px = 0; px < breedte; px++) {
      const cx: f64 = (px as f64) / breedte * 3.0 - 2.0;
      const cy: f64 = (py as f64) / breedte * 2.0 - 1.0;
      let x: f64 = 0.0;
      let y: f64 = 0.0;
      let i = 0;
      while (i < 200 && x * x + y * y < 4.0) {
        const t = x * x - y * y + cx;
        y = 2.0 * x * y + cy;
        x = t;
        i++;
      }
      if (i == 200) binnen++;
    }
  }
  return binnen;
}

// Tekst: telt de klinkers (a, e, i, o, u).
export function telKlinkers(tekst: string): i32 {
  let aantal = 0;
  for (let i = 0; i < tekst.length; i++) {
    const c = tekst.charCodeAt(i);
    if (c == 97 || c == 101 || c == 105 || c == 111 || c == 117) aantal++;
  }
  return aantal;
}
