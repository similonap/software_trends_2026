// De pagina: laadt het profielscherm, meet elke request en toont de resultaten.
// Dit bestand hoef je niet te lezen of te wijzigen.
import { laadMetRest } from './rest.js';
import { laadMetGraphQL } from './graphql.js';

const MARY = '1';
const VERTRAGING_MS = 300;

const $ = (sel, ouder = document) => ouder.querySelector(sel);
const getal = (n) => n.toLocaleString('nl-BE');
const bytesVan = (tekst) => new TextEncoder().encode(tekst).length;

function escape(tekst) {
  return String(tekst).replace(/[&<>"]/g, (t) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[t]);
}

// fetch, maar elke request wordt gemeten.
function maakHaal(requests, traag) {
  return async (url, opties = {}) => {
    const volledigeUrl = traag ? `${url}${url.includes('?') ? '&' : '?'}vertraging=${VERTRAGING_MS}` : url;
    const start = performance.now();
    const res = await fetch(volledigeUrl, opties);
    const tekst = await res.text();
    requests.push({
      methode: opties.method ?? 'GET',
      url,
      status: res.status,
      bytes: bytesVan(tekst),
      ms: performance.now() - start,
    });
    if (!res.ok && !tekst.startsWith('{')) throw new Error(`${res.status} bij ${url}`);
    return JSON.parse(tekst);
  };
}

const ontbreekt = '<span class="fout">ontbreekt in je query</span>';

function toonScherm(scherm) {
  const posts =
    scherm.posts === undefined
      ? `<li>${ontbreekt}</li>`
      : scherm.posts.map((t) => `<li>${escape(t)}</li>`).join('') || '<li><em>nog geen posts</em></li>';
  const volgers =
    scherm.volgers === undefined
      ? `<li>${ontbreekt}</li>`
      : scherm.volgers
          .map((v) => {
            const naam = v.naam === undefined ? ontbreekt : `<strong>${escape(v.naam)}</strong>`;
            if (!('nieuwstePost' in v)) return `<li>${naam}</li>`;
            const post =
              v.nieuwstePost === undefined ? ontbreekt : v.nieuwstePost === null ? '<em>nog geen posts</em>' : escape(v.nieuwstePost);
            return `<li>${naam}<br><span class="klein">nieuwste post: ${post}</span></li>`;
          })
          .join('');
  return `
    <div class="kaart">
      <h3>${scherm.naam === undefined ? ontbreekt : escape(scherm.naam)}</h3>
      <p class="label">Posts</p>
      <ul>${posts}</ul>
      <p class="label">Laatste 3 volgers</p>
      <ul>${volgers}</ul>
    </div>`;
}

function toonRequests(requests) {
  const rijen = requests
    .map(
      (r) => `<tr><td>${r.methode}</td><td><code>${escape(r.url)}</code></td><td>${r.status}</td>
              <td class="getal">${getal(r.bytes)}</td><td class="getal">${getal(Math.round(r.ms))} ms</td></tr>`,
    )
    .join('');
  return `<table class="requests"><thead><tr><th>Methode</th><th>URL</th><th>Status</th><th>Bytes</th><th>Tijd</th></tr></thead>
          <tbody>${rijen}</tbody></table>`;
}

// Toont het scherm precies wat het moet tonen? Pas dan is de meting eerlijk.
// Geeft een foutmelding terug, of null als alles klopt.
function controleer(scherm) {
  if (scherm.naam === undefined || scherm.posts === undefined || scherm.volgers === undefined) {
    return 'Het scherm is nog niet volledig: vul je query aan.';
  }
  if (!scherm.volgers.every((v) => v.naam !== undefined && !('nieuwstePost' in v && v.nieuwstePost === undefined))) {
    return 'Het scherm is nog niet volledig: vul je query aan.';
  }
  if (scherm.volgers.length !== 3) {
    return `Het scherm toont ${scherm.volgers.length} volgers in plaats van de laatste 3: pas je query aan.`;
  }
  return null;
}

async function laad(api) {
  const kolom = $(`#${api}`);
  const knop = $('button', kolom);
  const versie2 = $('#versie2').checked;
  const traag = $('#traag').checked;
  const requests = [];
  knop.disabled = true;
  $('.uitvoer', kolom).innerHTML = '<p>Bezig …</p>';

  const start = performance.now();
  try {
    const laadFunctie = api === 'rest' ? laadMetRest : laadMetGraphQL;
    const scherm = await laadFunctie(MARY, { versie2, haal: maakHaal(requests, traag) });
    const tijd = performance.now() - start;
    const ontvangen = requests.reduce((som, r) => som + r.bytes, 0);
    const nuttig = bytesVan(JSON.stringify(scherm));
    const procent = Math.round((100 * nuttig) / ontvangen);
    const probleem = controleer(scherm);

    $('.uitvoer', kolom).innerHTML = `
      ${toonScherm(scherm)}
      ${probleem ? `<p class="fout">${probleem} Deze meting komt niet in de tabel onderaan.</p>` : ''}
      <table class="meting">
        <tr><th>Requests</th><td class="getal">${requests.length}</td></tr>
        <tr><th>Ontvangen bytes</th><td class="getal">${getal(ontvangen)}</td></tr>
        <tr><th>Bytes die het scherm toont</th><td class="getal">${getal(nuttig)} (${procent}%)</td></tr>
        <tr><th>Tijd</th><td class="getal">${getal(Math.round(tijd))} ms</td></tr>
      </table>
      ${toonRequests(requests)}`;

    if (probleem) return;
    $('#metingen tbody').insertAdjacentHTML(
      'beforeend',
      `<tr><td>${api === 'rest' ? 'REST' : 'GraphQL'}</td><td>${versie2 ? '2' : '1'}</td><td>${traag ? 'traag' : 'snel'}</td>
       <td class="getal">${requests.length}</td><td class="getal">${getal(ontvangen)}</td>
       <td class="getal">${getal(nuttig)} (${procent}%)</td><td class="getal">${getal(Math.round(tijd))} ms</td></tr>`,
    );
    $('#metingen').hidden = false;
  } catch (fout) {
    $('.uitvoer', kolom).innerHTML = `<pre class="fout">${escape(fout.message)}</pre>${toonRequests(requests)}`;
  } finally {
    knop.disabled = false;
  }
}

$('#rest button').addEventListener('click', () => laad('rest'));
$('#graphql button').addEventListener('click', () => laad('graphql'));
