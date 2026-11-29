// Eenvoudige webserver voor dit labo, zonder dependencies.
// Gebruik: npm start            (poort 8080)
//          npm start -- 8081    (een andere poort, als 8080 bezet is)
//
// Belangrijk voor deel 1: een .wasm-bestand moet het MIME-type application/wasm
// krijgen, anders weigert WebAssembly.instantiateStreaming het (slide 21).
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('.', import.meta.url));
const poort = Number(process.argv[2]) || 8080;

const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.wasm': 'application/wasm',
  '.wat': 'text/plain; charset=utf-8',
  '.ts': 'text/plain; charset=utf-8',
  '.md': 'text/plain; charset=utf-8',
};

const server = createServer(async (req, res) => {
  const url = new URL(req.url, 'http://localhost');
  let pad = join(root, normalize(decodeURIComponent(url.pathname)));

  // Enkel bestanden uit de map van het labo.
  if (!pad.startsWith(root)) {
    res.writeHead(403).end();
    return;
  }

  try {
    if ((await stat(pad)).isDirectory()) {
      if (!url.pathname.endsWith('/')) {
        res.writeHead(301, { Location: url.pathname + '/' }).end();
        return;
      }
      pad = join(pad, 'index.html');
    }
    const inhoud = await readFile(pad);
    res.writeHead(200, {
      'Content-Type': mimeTypes[extname(pad)] ?? 'application/octet-stream',
      'Cache-Control': 'no-store', // altijd de nieuwste versie, ook na opnieuw bouwen
    });
    res.end(inhoud);
  } catch {
    res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
    res.end(`Niet gevonden: ${url.pathname}`);
  }
});

server.on('error', (fout) => {
  if (fout.code === 'EADDRINUSE') {
    console.error(`Poort ${poort} is bezet. Start met een andere poort: npm start -- ${poort + 1}`);
  } else {
    console.error(fout.message);
  }
  process.exit(1);
});

server.listen(poort, () => {
  console.log(`Labo WebAssembly draait op http://localhost:${poort}/`);
  console.log(`  Deel 1: http://localhost:${poort}/deel1-wat/`);
  console.log(`  Deel 2: http://localhost:${poort}/deel2-assemblyscript/`);
  console.log('Stoppen: Ctrl+C');
});
