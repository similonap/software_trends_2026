// De server van het labo: een GraphQL-API, een REST-API en de pagina's, op één poort.
// Gebruik: npm start            (poort 4000)
//          npm start -- 4001    (een andere poort, als 4000 bezet is)
//
//   /graphql   de GraphQL-API (POST) en GraphiQL (open de URL in je browser)
//   /api/...   een REST-API met dezelfde data
//   /          de pagina's van het labo
//
// Wat je in deel 3 aanpast, staat niet hier, maar in resolvers.mjs en beveiliging.mjs.
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { readFileSync } from 'node:fs';
import { extname, join, normalize } from 'node:path';
import { fileURLToPath } from 'node:url';
import { getOperationAST, GraphQLError, validate } from 'graphql';
import { createSchema, createYoga } from 'graphql-yoga';
import { renderGraphiQL } from '@graphql-yoga/render-graphiql';

import { verbind } from './databank.mjs';
import { maakLoaders, resolvers } from './resolvers.mjs';
import { extraRegels, SUGGESTIES } from './beveiliging.mjs';

const root = fileURLToPath(new URL('..', import.meta.url));
const poort = Number(process.argv[2]) || 4000;

// ---------- GraphQL ----------

const schema = createSchema({
  typeDefs: readFileSync(new URL('./schema.graphql', import.meta.url), 'utf8'),
  resolvers,
});

const welkom = `# Welkom in GraphiQL, de IDE voor GraphQL in je browser.
#
#   Ctrl+Enter        de query uitvoeren (Mac: Cmd+Enter), of de roze knop
#   Ctrl+Space        autocomplete
#   Docs              het schema verkennen: het eerste icoon linksboven
#   +                 een nieuw tabblad, voor een nieuwe query
#
# Variabelen vul je in onder "Variables", onderaan.

{
  allPersons(last: 3) {
    name
  }
}
`;

// Een fout in je eigen code (bv. een tikfout in resolvers.mjs) toont de server aan de client
// enkel als "Unexpected error.": interne details, die een aanvaller zouden helpen, lekken zo niet uit.
// De echte fout drukken we af in terminal 1.
function toonFoutenInResolvers(fouten = []) {
  const gezien = new Set();
  for (const fout of fouten) {
    const origineel = fout.originalError;
    if (!origineel || origineel instanceof GraphQLError) continue;
    const plaats = origineel.stack?.split('\n').find((r) => r.includes('/server/'))?.trim() ?? '';
    const sleutel = origineel.message + plaats;
    if (gezien.has(sleutel)) continue;
    gezien.add(sleutel);
    console.error(`!  Fout in de resolver van ${fout.path?.join('.')}: ${origineel.message}`);
    if (plaats) console.error(`   ${plaats}`);
  }
}

// Een plug-in die meet hoeveel databankaanroepen een operatie deed,
// en die de validatieregels uit beveiliging.mjs toevoegt.
const meting = {
  onValidate({ addValidationRule, setValidationFn, context }) {
    for (const regel of extraRegels) addValidationRule(regel);
    setValidationFn((schema, document, rules, _typeInfo, options) =>
      validate(schema, document, rules, { ...options, hideSuggestions: !SUGGESTIES }),
    );
    return ({ result }) => {
      if (result.length > 0 && context.req) context.req.labo.geweigerd = true;
    };
  },
  onExecute({ args }) {
    const operatie = getOperationAST(args.document, args.operationName);
    if (args.contextValue.req) args.contextValue.req.labo.operatie = operatie?.name?.value;
    return {
      onExecuteDone({ result, setResult }) {
        if (Symbol.asyncIterator in Object(result)) return;
        toonFoutenInResolvers(result.errors);
        const { db, start } = args.contextValue;
        setResult({
          ...result,
          extensions: {
            ...result.extensions,
            databankAanroepen: db.aanroepen,
            duurMs: Math.round(performance.now() - start),
          },
        });
      },
    };
  },
};

const yoga = createYoga({
  schema,
  context: ({ req }) => {
    const db = req?.labo?.db ?? verbind();
    return { db, loaders: maakLoaders(db), start: performance.now() };
  },
  plugins: [meting],
  renderGraphiQL,
  graphiql: { title: 'GraphiQL · labo GraphQL', defaultQuery: welkom },
  landingPage: false,
  logging: false, // Yoga logt zelf niets: ons eigen logboek staat hieronder
});

// ---------- REST ----------
// Klassieke resources per URL (slide 8 en 10). Elk endpoint geeft alle velden terug.

const restRoutes = [
  [/^\/api\/persons$/, (db) => db.allPersons()],
  [/^\/api\/persons\/([^/]+)$/, (db, id) => db.personById(id)],
  [/^\/api\/persons\/([^/]+)\/posts$/, (db, id) => db.postsByAuthor(id)],
  [/^\/api\/persons\/([^/]+)\/followers$/, (db, id) => db.followersOf(id)],
  [/^\/api\/posts\/([^/]+)$/, (db, id) => db.postById(id)],
  [/^\/api\/posts\/([^/]+)\/comments$/, (db, id) => db.commentsOnPost(id)],
];

async function rest(pad, req, res) {
  for (const [patroon, haal] of restRoutes) {
    const match = pad.match(patroon);
    if (!match) continue;
    if (req.method !== 'GET') {
      res.writeHead(405, { 'Content-Type': 'application/json' }).end(JSON.stringify({ fout: 'Enkel GET' }));
      return;
    }
    const resultaat = await haal(req.labo.db, decodeURIComponent(match[1] ?? ''));
    if (resultaat == null) {
      res.writeHead(404, { 'Content-Type': 'application/json' }).end(JSON.stringify({ fout: 'Niet gevonden' }));
      return;
    }
    res.writeHead(200, { 'Content-Type': 'application/json; charset=utf-8' }).end(JSON.stringify(resultaat));
    return;
  }
  res.writeHead(404, { 'Content-Type': 'application/json' }).end(JSON.stringify({ fout: 'Onbekend endpoint' }));
}

// ---------- Bestanden ----------

const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.graphql': 'text/plain; charset=utf-8',
  '.md': 'text/plain; charset=utf-8',
};

async function bestand(pad, res) {
  let doel = join(root, normalize(pad));
  if (!doel.startsWith(root)) {
    res.writeHead(403).end();
    return;
  }
  try {
    if ((await stat(doel)).isDirectory()) {
      if (!pad.endsWith('/')) {
        res.writeHead(301, { Location: pad + '/' }).end();
        return;
      }
      doel = join(doel, 'index.html');
    }
    const inhoud = await readFile(doel);
    res.writeHead(200, {
      'Content-Type': mimeTypes[extname(doel)] ?? 'application/octet-stream',
      'Cache-Control': 'no-store',
    });
    res.end(inhoud);
  } catch {
    res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' }).end(`Niet gevonden: ${pad}`);
  }
}

// ---------- Logboek in terminal 1 ----------

const MAX_SQL_REGELS = 12;
const getal = (n) => n.toLocaleString('nl-BE');

function telBytes(res) {
  let bytes = 0;
  const { write, end } = res;
  res.write = function (stuk, ...rest) {
    if (stuk) bytes += Buffer.byteLength(stuk);
    return write.call(this, stuk, ...rest);
  };
  res.end = function (stuk, ...rest) {
    if (stuk && typeof stuk !== 'function') bytes += Buffer.byteLength(stuk);
    return end.call(this, stuk, ...rest);
  };
  return () => bytes;
}

function log(req, res, pad, bytes) {
  const { db, start, operatie, geweigerd } = req.labo;
  const delen = [`${req.method.padEnd(4)} ${pad}`];
  if (pad.startsWith('/graphql')) delen.push(operatie ?? '(naamloze operatie)');
  if (geweigerd) delen.push('geweigerd bij de validatie');
  delen.push(`${getal(db.aanroepen)} databankaanroep${db.aanroepen === 1 ? '' : 'en'}`);
  delen.push(`${getal(Math.round(performance.now() - start))} ms`);
  delen.push(`${getal(bytes)} bytes`);
  if (res.statusCode !== 200) delen.push(`status ${res.statusCode}`);
  console.log(delen.join('  ·  '));
  for (const sql of db.sql.slice(0, MAX_SQL_REGELS)) console.log(`       ${sql}`);
  if (db.sql.length > MAX_SQL_REGELS) console.log(`       … en nog ${getal(db.sql.length - MAX_SQL_REGELS)} andere`);
}

// ---------- De server ----------

const wacht = (ms) => new Promise((klaar) => setTimeout(klaar, ms));

const server = createServer(async (req, res) => {
  const url = new URL(req.url, 'http://localhost');
  const pad = decodeURIComponent(url.pathname);
  const isApi = pad.startsWith('/graphql') || pad.startsWith('/api/');

  if (!isApi) return bestand(pad, res);

  // ?vertraging=300 bootst een traag (mobiel) netwerk na: de server wacht eerst 300 ms.
  const vertraging = Math.min(Number(url.searchParams.get('vertraging')) || 0, 5000);
  if (vertraging) {
    url.searchParams.delete('vertraging');
    req.url = url.pathname + url.search;
    await wacht(vertraging);
  }

  req.labo = { db: verbind(), start: performance.now() };
  const bytes = telBytes(res);
  res.on('finish', () => {
    // GraphiQL zelf (de pagina) en verbindingen zonder databankwerk loggen we niet.
    const isGraphiQL = req.method === 'GET' && (req.headers.accept ?? '').includes('text/html');
    if (!isGraphiQL) log(req, res, pad, bytes());
  });

  if (pad.startsWith('/graphql')) return yoga(req, res);
  try {
    await rest(pad, req, res);
  } catch (fout) {
    console.error(fout);
    if (!res.headersSent) res.writeHead(500).end();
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
  console.log(`Labo GraphQL draait op http://localhost:${poort}/`);
  console.log(`  GraphiQL:  http://localhost:${poort}/graphql`);
  console.log(`  Deel 1:    http://localhost:${poort}/deel1-rest-vs-graphql/`);
  console.log(`  REST-API:  http://localhost:${poort}/api/persons/1`);
  console.log('Stoppen: Ctrl+C. Bewaar je een bestand in server/, dan herstart de server vanzelf.');
  console.log('');
});
