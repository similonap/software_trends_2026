// npm run controle: toont de versies. Zie je vier versienummers, dan ben je klaar.
import { readFileSync } from 'node:fs';

const versie = (pakket) =>
  JSON.parse(readFileSync(new URL(`../node_modules/${pakket}/package.json`, import.meta.url), 'utf8')).version;

console.log(`Node ${process.version}`);
for (const pakket of ['graphql', 'graphql-yoga', 'dataloader']) {
  console.log(`${pakket} ${versie(pakket)}`);
}
