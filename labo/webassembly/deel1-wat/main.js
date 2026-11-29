// Laadt optellen.wasm, zoals op slide 21.

// Het import-object: functies die JavaScript aan de module meegeeft.
// De namen "math" en "callback" staan ook in optellen.wat.
const imports = {
  math: {
    callback: (x) => console.log('resultaat:', x),
  },
};

const melding = document.querySelector('#melding');

try {
  // De browser compileert de module terwijl ze nog binnenkomt.
  const { instance } = await WebAssembly.instantiateStreaming(fetch('optellen.wasm'), imports);

  // De exports roep je aan als gewone JavaScript-functies.
  console.log('add(2, 3) geeft terug:', instance.exports.add(2, 3));

  // Voor 1.3: add en jsAdd zijn zo bruikbaar in de console van DevTools.
  window.add = instance.exports.add;
  window.jsAdd = (a, b) => a + b;
  window.wasm = instance.exports; // alle exports, bv. wasm.add(2, 3)

  // Voor 1.2: de grootte en de eerste 8 bytes van het bestand tonen.
  const bytes = new Uint8Array(await (await fetch('optellen.wasm')).arrayBuffer());
  document.querySelector('#grootte').textContent = `${bytes.length} bytes`;
  document.querySelector('#bytes').textContent = [...bytes.slice(0, 8)]
    .map((b) => b.toString(16).padStart(2, '0'))
    .join(' ');

  melding.textContent = 'De module is geladen. Open de console (F12).';
} catch (fout) {
  melding.textContent = `De module laden lukte niet: ${fout.message}. Bouwde je ze al met npm run wat?`;
  melding.classList.add('fout');
  console.error(fout);
}
