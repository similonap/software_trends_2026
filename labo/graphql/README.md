# Labo: GraphQL, van query tot server

Software Trends · GraphQL: de API-taal voor mensen en agents (2026–2027) · **60 minuten**

In de les zag je dat GraphQL de client laat kiezen welke data hij krijgt, dat het schema een contract is tussen client en server, en dat die vrijheid een prijs heeft op de server. In dit labo test je die drie beweringen zelf. Je laadt hetzelfde scherm met REST en met GraphQL, en meet het verschil. Je ontdekt wat het schema tegenhoudt. En je kijkt in de server: hoeveel werk kost één query, en hoe bescherm je hem?

De code staat klaar. Je schrijft zelf maar een paar regels: het werk zit in voorspellen, meten en verklaren. Een coding agent heb je niet nodig.

## Planning

| Tijd | Onderdeel | Theorie (slides) |
|---|---|---|
| 0–3 | Start: `npm start`, verslag openen | |
| 3–17 | [Deel 1: REST versus GraphQL](deel1-rest-vs-graphql/OPDRACHT.md) | 8–13, 16–17 |
| 17–32 | [Deel 2: het schema als contract](deel2-schema/OPDRACHT.md) | 14–15, 18, 21–23, 32, 35 |
| 32–50 | [Deel 3: de server: resolvers, N+1 en beveiliging](deel3-server/OPDRACHT.md) | 24–26, 41, 43, 46 |
| 50–60 | Afsluitende reflectie (onderaan dit document) | 44, 46–51 |

Elke opdracht vermeldt hoeveel tijd je ervoor hebt. Loop je achter op het schema? Sla dan de bonusopdrachten over, niet de reflectievragen.

## Vooraf (thuis, ± 10 minuten)

Het labo start met alles geïnstalleerd.

1. Installeer **Node.js 22.12 of nieuwer** (`node -v`) en **Google Chrome**.
2. Haal het labo binnen met `git clone`, of pak de zip uit.
3. Open een terminal in de map `labo/graphql` en voer uit:
   ```
   npm install
   npm run controle
   ```
   Zie je vier versienummers (Node, `graphql`, `graphql-yoga` en `dataloader`), dan ben je klaar.

## Het project

Het hele labo is één project in de map `labo/graphql`:

| Map | Wat |
|---|---|
| `server/` | de server: het schema, de resolvers, een nagebootste databank en de beveiliging |
| `deel1-rest-vs-graphql/` | een pagina die hetzelfde scherm laadt met REST en met GraphQL |
| `deel2-schema/` | enkel de opdracht: je werkt in GraphiQL |
| `deel3-server/` | enkel de opdracht: je werkt in `server/` en in GraphiQL |

De data is een klein blogplatform, zoals het voorbeeld op slide 10, met 40 personen, 120 posts en 215 comments. Mary heeft het id `"1"`.

**Eén terminal is genoeg.** Voer in `labo/graphql` het commando `npm start` uit, en laat het het hele labo draaien. In de opdrachten heet die terminal **terminal 1**. Alles staat dan op http://localhost:4000/. Is poort 4000 bezet, gebruik dan `npm start -- 4001`, en vervang in elke link in de opdrachten `4000` door `4001`.

Bij elke request naar de API drukt de server een regel af, met hoeveel databankaanroepen hij deed. Die regels heb je nodig in deel 2 en 3. Bewaar je een bestand in `server/`, dan herstart de server vanzelf.

## GraphiQL

GraphiQL is een IDE voor GraphQL in je browser: http://localhost:4000/graphql.

| Wat | Hoe |
|---|---|
| Een query uitvoeren | **Ctrl+Enter** (Mac: **Cmd+Enter**) of de roze knop |
| Autocomplete | **Ctrl+Space** |
| Het schema bekijken | **Docs**: het eerste icoon linksboven |
| Variabelen invullen | het paneel **Variables**, onder de query |
| Een nieuwe query, zonder de vorige te verliezen | het **+** bovenaan |

## Voorspellen, testen, verklaren

Bij elke opdracht werk je in drie stappen:

1. **Voorspellen**: schrijf op wat je verwacht, vóór je iets uitvoert.
2. **Testen**: voer het uit en noteer wat je ziet.
3. **Verklaren**: leg het verschil uit met de begrippen uit de theorie.

Alles wat je moet opschrijven, staat aangeduid met **Noteer**. Elk deel eindigt met twee **reflectievragen**: daar koppel je je resultaten aan de theorie, en dat is het belangrijkste deel van je verslag. Een goed antwoord gebruikt de juiste begrippen en verwijst naar iets wat je zelf gemeten of gezien hebt. Een paar zinnen volstaan.

Gebruik [`verslag-sjabloon.md`](verslag-sjabloon.md) als start voor je verslag.

Gebruik je toch een coding agent? Dat mag, maar laat hem geen voorspellingen of reflecties schrijven: daar gaat het labo over. De regels voor de agent staan in [`AGENTS.md`](AGENTS.md).

## Indienen

Dien enkel je verslag in (PDF of Markdown). De queries en de paar regels code die je zelf schreef, plak je in het verslag.

## Afsluitende reflectie (10 minuten)

Beantwoord elke vraag in maximaal acht regels.

**A. Altijd GraphQL?** Een collega zegt: *"GraphQL is altijd beter dan REST: minder requests en minder bytes."* Klopt dat? Gebruik minstens één voordeel en één nadeel dat je zelf zag in dit labo. Betrek ook caching (slide 44) en slide 51.

**B. Een agent als client.** Stel dat een AI-agent zelf vragen beantwoordt met deze API (slide 46–50). Wat uit dit labo helpt de agent om de API te leren kennen en om zijn fouten te verbeteren? Wat doen de instellingen uit 3.4 voor de agent, en voor een aanvaller? Welke van de twee strategieën van slide 48 zou je kiezen, en waarom?
