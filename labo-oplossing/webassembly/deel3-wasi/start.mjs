// Voert lezer.wasm uit in de WASI-runtime die in Node ingebouwd is.
// Gebruik: npm run wasi -- <bestand> [<bestand> ...]
import { readFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import { WASI } from 'node:wasi';

// De map data/ naast dit script, als volledig pad op jouw computer.
const dataMap = fileURLToPath(new URL('./data', import.meta.url));

const wasi = new WASI({
  version: 'preview1',
  args: ['lezer', ...process.argv.slice(2)],
  env: {}, // bonus: env: { API_SLEUTEL: 'test-123' }
  preopens: {
    '/data': dataMap, // 3.3
  },
});

const module = await WebAssembly.compile(await readFile(new URL('./lezer.wasm', import.meta.url)));
const instance = await WebAssembly.instantiate(module, wasi.getImportObject());
wasi.start(instance);
