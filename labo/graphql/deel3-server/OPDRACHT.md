# Deel 3: de server: resolvers, N+1 en beveiliging (18 minuten)

**Theorie:**
- slide 24: drie architecturen voor een GraphQL-server
- slide 25: resolvers, één functie per veld
- slide 26: het N+1-probleem op de server en DataLoader
- slide 41: het aanvalsoppervlak van GraphQL
- slide 43: verdediging: limieten, trusted documents en autorisatie
- slide 46: waarom GraphQL en agents goed samengaan

## Leerdoelen

- Je kan uitleggen hoe een server een query uitvoert met resolvers.
- Je kan het N+1-probleem meten en oplossen met DataLoader.
- Je kan uitleggen waarom de vrijheid van GraphQL een aanvalsoppervlak is, en een limiet instellen.

## Het project

| Bestand | Wat |
|---|---|
| `server/resolvers.mjs` | de resolvers: een functie per veld. **Hier pas je 3.3 aan.** |
| `server/databank.mjs` | een nagebootste databank. Elke aanroep kost 2 ms en wordt gelogd als SQL. |
| `server/beveiliging.mjs` | drie instellingen. **Die pas je aan in 3.4.** |
| `server/schema.graphql` | het schema uit deel 2 |

Bewaar je een bestand in `server/`, dan herstart de server vanzelf. Terminal 1 toont dan `Restarting 'server/index.mjs'`.

Elk antwoord van een query die uitgevoerd werd, eindigt in GraphiQL met `extensions`: daar staan `databankAanroepen` en `duurMs` (hoe lang de server bezig was met de uitvoering). Terminal 1 toont de SQL van elke aanroep. De tijd in terminal 1 is die van de hele request, en dus iets langer, zeker bij de eerste request na een herstart. Noteer telkens `duurMs`.

## 3.1 Resolvers lezen (2 min)

Open `server/resolvers.mjs`. **Noteer:**
1. Welke velden van `Post` hebben een eigen resolver? Waar komt de waarde van `title` vandaan?
2. In `Post.author`: wat is `post`, het eerste argument? Het schema heeft geen veld `authorId`. Waar komt `post.authorId` dan vandaan?

## 3.2 Het N+1-probleem meten (3 min)

Vul eerst de kolom *Voorspelling* in: hoeveel databankaanroepen? Voer daarna elke query uit in GraphiQL.

| Query | Voorspelling | `databankAanroepen` | `duurMs` |
|---|---|---|---|
| `{ allPosts(last: 10) { title } }` | | | |
| `{ allPosts(last: 10) { title author { name } } }` | | | |
| `{ allPosts(last: 10) { title author { name } comments { text author { name } } } }` | | | |

Bekijk in terminal 1 de SQL van de tweede query. **Noteer** welke `SELECT` er meer dan één keer loopt, met precies dezelfde id.

## 3.3 DataLoader (4 min)

In `maakLoaders` staat al een DataLoader `person` (slide 26). Geen enkele resolver gebruikt hem nog.

1. Vervang in de resolver `Post.author` de aanroep `db.personById(post.authorId)` door `loaders.person.load(post.authorId)`. De resolver moet `loaders` dan uit de context halen in plaats van `db`:
   ```js
   author: (post, _, { loaders }) => loaders.person.load(post.authorId),
   ```
2. Bewaar. **Voorspelling:** hoeveel databankaanroepen doet de tweede query van 3.2 nu? Hoeveel id's staan er in de lijst `IN (...)` van de SQL?
3. Voer de tweede query opnieuw uit. **Noteer** `databankAanroepen`, `duurMs` en de SQL. Waarom staan er minder id's in de lijst dan er posts zijn?

Krijg je *Unexpected error.*? Kijk dan in terminal 1: daar staat de echte fout, met het regelnummer. Aan de client toont de server geen interne details: die zouden een aanvaller helpen.

## 3.4 De prijs van vrijheid (5 min)

Een client mag elke query sturen die het schema toelaat. Ook deze:

```graphql
{
  allPosts {
    author {
      posts {
        author {
          posts {
            title
          }
        }
      }
    }
  }
}
```

1. **Voorspelling:** meer of minder dan 100 databankaanroepen? Voer de query uit. **Noteer** `databankAanroepen`, `duurMs` en het aantal bytes (de regel in terminal 1).
2. Maak de query twee niveaus dieper: vervang de binnenste `title` door `author { posts { title } }`. **Voorspelling:** hoeveel keer trager? Voer uit (dat duurt enkele seconden) en **noteer** dezelfde drie getallen.
3. Open `server/beveiliging.mjs` en zet `MAX_DIEPTE` op `5`. Bewaar en voer de query van stap 1 opnieuw uit. **Noteer** de foutmelding en het aantal databankaanroepen.
4. Werkt de pagina van deel 1 nog, met versie 2? Probeer het. **Noteer** waarom wel of niet.
5. Zet in `server/beveiliging.mjs` ook `SUGGESTIES` op `false`. Bewaar en voer `{ allPersons { nam } }` opnieuw uit. **Noteer** het verschil met 2.3.

## Bonus

Alleen als je tijd over hebt.

1. **Introspectie uit.** Zet `INTROSPECTIE` op `false` en herlaad GraphiQL. Wat gebeurt er met de Docs en met autocomplete? Werkt de pagina van deel 1 nog?
2. **Nog een loader.** De derde query van 3.2 doet nog altijd veel aanroepen. Gebruik `loaders.person` ook in `Comment.author`. Schrijf daarna in `maakLoaders` een tweede DataLoader `comments`, die met `db.commentsOnPosts(postIds)` de comments van alle posts in één aanroep ophaalt. Let op: `db.commentsOnPosts` geeft één lijst met alle comments, maar de loader moet voor elk post-id een eigen lijst teruggeven, in dezelfde volgorde als de id's. Filter dus per id op `postId`, zoals de loader `person` per id zoekt met `find`. Gebruik de loader in `Post.comments`. Hoeveel aanroepen blijven er over?

## Reflectievragen (4 min)

1. **Het N+1-probleem verhuist.** In deel 1 deed de client één request. Hoeveel databankaanroepen kostte één request in 3.2 op de server, voor en na 3.3? Leg uit wat DataLoader daarbij doet: wat is *batching*, wat is *caching* (slide 26)? Waarom maakt de server voor elke request nieuwe loaders, en niet één keer voor alle requests samen?
2. **Het aanvalsoppervlak.** Wat toonde 3.4 over diepe queries (slide 41)? Tegen welke dure query helpt een dieptelimiet niet? Welke verdediging van slide 43 zou je kiezen voor je eigen app met het profielscherm, en waarom kan dat niet voor een publieke API?
