# Deel 2: het schema als contract (15 minuten)

**Theorie:**
- slide 14: het schema, een contract tussen client en server
- slide 15: Schema Definition Language (SDL)
- slide 18: variabelen, aliassen en fragmenten
- slide 21: de root types `Query`, `Mutation` en `Subscription`
- slide 22: introspectie
- slide 23: de vorm van een antwoord: `data` en `errors`
- slide 32: `@oneOf`
- slide 35: fouten en nullability (null bubbling)
- bonus: slide 19–20, mutations en subscriptions

## Leerdoelen

- Je kan een schema lezen in SDL en verkennen met introspectie.
- Je kan een query schrijven met variabelen, aliassen en een fragment.
- Je kan uitleggen wat het schema tegenhoudt vóór de uitvoering, en wat er gebeurt als een veld faalt tijdens de uitvoering.

## Het project

Je werkt in GraphiQL: http://localhost:4000/graphql. Het schema staat in `server/schema.graphql`. Houd terminal 1 in het oog: bij elke request toont de server hoeveel databankaanroepen hij deed.

Open voor elke nieuwe query een nieuw tabblad in GraphiQL (het **+** bovenaan). Zo houd je je vorige queries bij.

## 2.1 Het schema verkennen (3 min)

1. Open `server/schema.graphql`. **Noteer:** welke velden kan je opvragen op het hoogste niveau (in `Query`)? Wat betekent `[Person!]!` bij `allPersons`?
2. Open in GraphiQL de **Docs** (het eerste icoon linksboven) en klik op `Query` en daarna op `Person`. Waar haalt GraphiQL de uitleg bij elk veld vandaan?
3. GraphiQL kende het schema al voor je een query schreef. Open DevTools (F12) › **Network** en kies de filter **Fetch/XHR**. Herlaad GraphiQL en klik op de eerste request `graphql`. **Noteer** de `operationName` in het tabblad *Payload*, en hoeveel databankaanroepen deze request kostte (terminal 1).
4. Voer de introspectiequery van slide 22 zelf uit, met `ofType` erbij:
   ```graphql
   {
     __type(name: "Person") {
       fields { name type { kind name ofType { name } } }
     }
   }
   ```
   **Noteer** hoe het antwoord toont dat `name` een `String!` is.

## 2.2 Variabelen, aliassen en een fragment (4 min)

Schrijf één query `Vergelijk` die twee personen naast elkaar opvraagt (slide 18):
- met twee variabelen `$a` en `$b` van het type `ID!`. Hun waarden vul je in onder **Variables**: `{ "a": "1", "b": "4" }`;
- met de aliassen `eerste` en `tweede`, omdat je hetzelfde veld `person` twee keer opvraagt;
- met één fragment `Kaart` op `Person`, met `name`, `city` en de titels van de posts. Je gebruikt het fragment voor beide personen.

**Noteer** je query. Verander daarna in **Variables** de waarde van `b` in `"999"`. **Noteer** wat `tweede` wordt. Waarom is dat geen fout? Kijk naar het type van `person` in het schema.

## 2.3 Wat het schema tegenhoudt (3 min)

Vul eerst de kolom *Voorspelling* in: aanvaard of geweigerd? Voer daarna elke query uit. **Noteer** de foutmelding, en in terminal 1 hoeveel databankaanroepen er waren.

| Query | Voorspelling | Foutmelding | Databankaanroepen |
|---|---|---|---|
| `{ allPersons { nam } }` | | | |
| `{ allPosts(last: "3") { title } }` | | | |
| `{ person(by: { id: "1", name: "Mary" }) { name } }` | | | |
| `{ allPersons }` | | | |

**Noteer** ook welke HTTP-statuscode GraphiQL voor deze queries krijgt (tabblad **Network**). Je vergelijkt die zo meteen met 2.4.

## 2.4 Een veld dat faalt (3 min)

De velden `recommendations` en `popularity` komen van een aanbevelingsdienst, en die ligt plat. Zoek hun type op in het schema. Vul dan de kolom *Voorspelling* in: wat komt er in `data`? Voer daarna elke query uit.

| Query | Voorspelling `data` | Resultaat `data` |
|---|---|---|
| `{ person(by: { name: "Mary" }) { name recommendations { title } } }` | | |
| `{ person(by: { name: "Mary" }) { name popularity } }` | | |
| `{ allPersons(last: 3) { name popularity } }` | | |

**Noteer** bij de eerste query ook het `path` in `errors`, en de HTTP-statuscode. Waarom is die anders dan in 2.3? Lees bij slide 23 over *GraphQL over HTTP*, en kijk in het tabblad **Network** welke header `Accept` GraphiQL meestuurt.

## Bonus: data wijzigen en realtime

Alleen als je tijd over hebt (slide 19–20).

1. Open in GraphiQL een nieuw tabblad en voer deze subscription uit. Het antwoord blijft openstaan: de server stuurt iets zodra er een nieuwe post is.
   ```graphql
   subscription {
     newPost { title author { name } }
   }
   ```
2. Schrijf in een ander tabblad een mutation `createPost` die een post maakt voor Mary, met de argumenten `authorId: "1"`, een `title` en een `body`. Vraag in hetzelfde antwoord het `id` en de `title` terug. Wat verschijnt er in het tabblad met de subscription?
3. Geef de post met id `p1` een like met `likePost`, en vraag in hetzelfde antwoord het nieuwe aantal `likes` terug.

Nieuwe posts en likes staan enkel in het geheugen: na een herstart van de server zijn ze weg. **Herstart de server na deze bonus** (Ctrl+C en opnieuw `npm start`), anders kloppen je metingen in deel 3 niet.

## Reflectievragen (2 min)

1. **Het schema als contract.** In 2.3 liep er geen enkele databankaanroep. Waarom niet? Wat heeft een frontendteam daaraan? En een AI-agent die een veld verkeerd schrijft (slide 14, 46)?
2. **Nullability.** Verklaar de drie resultaten van 2.4 met de `!` in het schema (slide 35). Een collega wil alle velden non-null maken, "want dat is duidelijker". Wat is het risico? En wat is het nadeel als je alles nullable maakt?
