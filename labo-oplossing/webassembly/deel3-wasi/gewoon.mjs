// Hetzelfde programma als lezer.wasm, maar als gewoon Node-script, zonder sandbox.
// Gebruik: npm run gewoon -- <bestand> [<bestand> ...]
import { readFileSync } from 'node:fs';

const paden = process.argv.slice(2);

if (paden.length === 0) {
  console.log('Geef een of meer bestanden mee, bv.: npm run gewoon -- deel3-wasi/geheim.txt');
}

for (const pad of paden) {
  try {
    console.log(`OK   ${pad}\n${readFileSync(pad, 'utf8').trimEnd()}\n`);
  } catch (fout) {
    console.log(`FOUT ${pad}: ${fout.message}\n`);
  }
}

// Omgevingsvariabelen bevatten vaak paden, gebruikersnamen of zelfs sleutels.
console.log(`Omgevingsvariabelen die ik zie: ${Object.keys(process.env).length}`);
console.log(process.env.API_SLEUTEL ? `API_SLEUTEL = ${process.env.API_SLEUTEL}` : 'API_SLEUTEL: niet gevonden');
