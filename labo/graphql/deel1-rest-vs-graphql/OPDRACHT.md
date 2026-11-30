# Deel 1: REST versus GraphQL (14 minuten)

**Theorie:**
- slide 8: REST, resources en URL's
- slide 9: het versieprobleem van REST
- slide 10–11: een blogapp met REST en met GraphQL
- slide 12: overfetching, underfetching en het N+1-probleem
- slide 13: snelle productiteraties
- slide 16–17: queries en geneste queries

## Leerdoelen

- Je kan een GraphQL-query schrijven die exact de velden vraagt die een scherm nodig heeft.
- Je kan over- en underfetching herkennen en meten.
- Je kan uitleggen waarom een nieuwe versie van een scherm bij REST vaak backendwerk vraagt, en bij GraphQL niet.

## Het project

Het scherm uit de les (slide 10–11): de naam van Mary, de titels van haar posts en de namen van haar laatste drie volgers. Draait `npm start` nog niet? Start het dan in terminal 1.

| Bestand | Wat |
|---|---|
| `rest.js` | laadt het scherm met de REST-API. Dit is klaar. |
| `graphql.js` | laadt het scherm met de GraphQL-API. **De query schrijf je zelf.** |
| `pagina.js` | meet elke request en toont het resultaat. Dit hoef je niet te lezen. |

## 1.1 REST: lezen en voorspellen (3 min)

1. Open `rest.js`. Welke drie URL's vraagt het scherm op?
2. Open http://localhost:4000/api/persons/1/followers in je browser.
   **Noteer:** welke velden geeft het endpoint voor elke volger terug, en welke daarvan toont het scherm? Hoeveel volgers geeft het endpoint, en hoeveel toont het scherm?
3. **Voorspelling:** welk percentage van alle ontvangen bytes toont het scherm: ongeveer 3%, 30% of 90%?
4. Open http://localhost:4000/deel1-rest-vs-graphql/ en klik op **Laad met REST**. **Noteer** het aantal requests, de ontvangen bytes en de bytes die het scherm toont.

## 1.2 De GraphQL-query schrijven (4 min)

1. Open GraphiQL in een nieuw tabblad: http://localhost:4000/graphql. Vervang de voorbeeldquery door deze, en voer ze uit met **Ctrl+Enter** (Mac: **Cmd+Enter**) of de roze knop:
   ```graphql
   {
     person(by: { id: "1" }) {
       name
     }
   }
   ```
2. Breid de query uit tot ze precies geeft wat het scherm toont: ook de titels van Mary's posts en de namen van haar laatste drie volgers. Tips:
   - **Ctrl+Space** geeft autocomplete: welke velden heeft een `Person`?
   - Bekijk `followers` in de Docs (het eerste icoon linksboven): welk argument kan je meegeven?
3. Kopieer alle velden tussen de accolades van `person(by: …) { … }` naar `PROFIEL_QUERY` in `graphql.js`, op de plaats van `# TODO 1.2`. In `graphql.js` staat `$id` in plaats van `"1"`: de pagina geeft die waarde apart mee, als variabele (deel 2).
4. Bewaar, herlaad de pagina van deel 1 en klik op **Laad met GraphQL**. Het scherm moet er hetzelfde uitzien als bij REST. Staat er *ontbreekt in je query*? Dan mist er nog een veld.
5. **Noteer** je query en de meting. Vergelijk met REST: klopte je voorspelling?

## 1.3 In het netwerk (1 min)

Open DevTools (F12) › **Network** en klik nog eens op beide knoppen. **Noteer** welke HTTP-methode en welke URL de GraphQL-request gebruikt. Waar staat welke data de client wil: in de URL, zoals bij REST, of in de body (het tabblad *Payload*)?

## 1.4 Versie 2 van het scherm (4 min)

Het productteam wil een nieuwe versie: bij elke volger ook de titel van zijn **nieuwste post**.

1. **Voorspelling:** hoeveel requests doet REST voor versie 2?
2. Vink **Versie 2** aan en klik op **Laad met REST**. Lees in `rest.js` het stuk bij `if (versie2)`. **Noteer** waarom er meer requests zijn, en waarom ze niet tegelijk met de eerste drie vertrekken.
3. Vul `PROFIEL_QUERY_V2` in `graphql.js` in: kopieer de velden uit 1.2 en voeg per volger de titel van zijn nieuwste post toe. Tip: ook `posts` heeft een argument `last`. Test eerst in GraphiQL.
4. Bewaar, herlaad en klik op **Laad met GraphQL** (met **Versie 2** aangevinkt).
5. Vink ook **Traag netwerk** aan: elke request duurt dan 300 ms langer, zoals op een slechte mobiele verbinding. Meet de vier combinaties: REST en GraphQL, versie 1 en versie 2.
6. **Noteer** de tabel *Alle metingen* onderaan de pagina, met minstens de vier metingen op het trage netwerk.

## Bonus: waar zit de rest?

Alleen als je tijd over hebt. Zelfs bij GraphQL toont het scherm niet 100% van de ontvangen bytes. Bekijk het antwoord in het tabblad **Network** › *Response*. Wat zit er nog meer in dan wat het scherm toont?

## Reflectievragen (2 min)

1. **Over- en underfetching.** Gebruik je metingen. Waar zag je overfetching, waar underfetching, en hoe vermeed GraphQL allebei (slide 12)?
2. **Een nieuwe versie van het scherm.** Voor versie 2 voegde jij een paar regels toe aan je query, en aan de server veranderde niets. Wat had het backendteam moeten bouwen om versie 2 met REST even zuinig te maken? Waarom leidt dat op termijn tot `/api/v2/...` (slide 9, 13)? Wat toonde het trage netwerk?
