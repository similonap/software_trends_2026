# Verslag labo: GraphQL, van query tot server

Naam:
Klas:
Datum:
Browser en versie (bv. Chrome 158):

---

## Deel 1: REST versus GraphQL

### 1.1 REST

- Welke velden geeft een volger terug, en welke toont het scherm:
- Hoeveel volgers geeft het endpoint, en hoeveel toont het scherm:
- Voorspelling (3%, 30% of 90%):
- Meting REST (requests, ontvangen bytes, bytes die het scherm toont):

### 1.2 De GraphQL-query

```graphql

```

- Meting GraphQL (requests, ontvangen bytes, bytes die het scherm toont):
- Klopte je voorspelling:

### 1.3 In het netwerk

- Methode en URL van de GraphQL-request:
- Waar staat welke data de client wil:

### 1.4 Versie 2

- Voorspelling (aantal requests REST):
- Waarom meer requests, en waarom niet tegelijk:

Mijn query voor versie 2:

```graphql

```

| API | Versie | Netwerk | Requests | Ontvangen bytes | Bytes die het scherm toont | Tijd |
|---|---|---|---|---|---|---|
| REST | 1 | traag | | | | |
| GraphQL | 1 | traag | | | | |
| REST | 2 | traag | | | | |
| GraphQL | 2 | traag | | | | |

### Reflectievragen deel 1

1.
2.

---

## Deel 2: het schema als contract

### 2.1 Het schema verkennen

- Velden in `Query`:
- Wat `[Person!]!` betekent:
- Waar GraphiQL de uitleg vandaan haalt:
- `operationName` van de eerste request, en hoeveel databankaanroepen:
- Hoe het antwoord toont dat `name` een `String!` is:

### 2.2 Variabelen, aliassen en een fragment

```graphql

```

- Wat `tweede` wordt met `"b": "999"`, en waarom dat geen fout is:

### 2.3 Wat het schema tegenhoudt

| Query | Voorspelling | Foutmelding | Databankaanroepen |
|---|---|---|---|
| `{ allPersons { nam } }` | | | |
| `{ allPosts(last: "3") { title } }` | | | |
| `{ person(by: { id: "1", name: "Mary" }) { name } }` | | | |
| `{ allPersons }` | | | |

HTTP-statuscode:

### 2.4 Een veld dat faalt

| Query | Voorspelling `data` | Resultaat `data` |
|---|---|---|
| `{ person(by: { name: "Mary" }) { name recommendations { title } } }` | | |
| `{ person(by: { name: "Mary" }) { name popularity } }` | | |
| `{ allPersons(last: 3) { name popularity } }` | | |

- `path` bij de eerste query:
- HTTP-statuscode:

### Reflectievragen deel 2

1.
2.

---

## Deel 3: de server

### 3.1 Resolvers

- Velden van `Post` met een eigen resolver, en waar `title` vandaan komt:
- Wat `post` is in `Post.author`, en waar `post.authorId` vandaan komt:

### 3.2 Het N+1-probleem

| Query | Voorspelling | `databankAanroepen` | `duurMs` |
|---|---|---|---|
| `allPosts(last: 10) { title }` | | | |
| `… { title author { name } }` | | | |
| `… met comments en hun author` | | | |

- Welke `SELECT` loopt meer dan één keer met dezelfde id:

### 3.3 DataLoader

Mijn regel code:

```js

```

- Voorspelling (aanroepen, aantal id's):
- Resultaat (`databankAanroepen`, `duurMs`, de SQL):
- Waarom minder id's dan posts:

### 3.4 De prijs van vrijheid

| Query | Voorspelling | `databankAanroepen` | `duurMs` | Bytes |
|---|---|---|---|---|
| diepe query (stap 1) | | | | |
| twee niveaus dieper (stap 2) | | | | |

- Foutmelding met `MAX_DIEPTE = 5`, en het aantal databankaanroepen:
- Werkt deel 1 nog, en waarom:
- Verschil met 2.3, nu `SUGGESTIES = false`:

### Reflectievragen deel 3

1.
2.

---

## Afsluitende reflectie

A.

B.
