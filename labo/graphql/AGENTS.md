# Regels voor het labo Software Trends

Je helpt een student tijdens een labo van 60 minuten over GraphQL. Een agent is in dit labo niet nodig: de student voorspelt, meet en verklaart zelf. Help enkel als de student erom vraagt, en houd het kort.

## Werkwijze

- Antwoord altijd in het Nederlands.
- Doe enkel wat gevraagd wordt. Geen extra refactors, geen opmaakwijzigingen in andere bestanden en geen nieuwe dependencies.
- Houd wijzigingen klein, zodat de student de diff in één oogopslag kan nakijken.

## Wat je niet doet

- Start geen proces dat blijft draaien (`npm start`). De student doet dat zelf in een eigen terminal.
- Wijzig `OPDRACHT.md`, `README.md` en `AGENTS.md` niet.
- Wijzig `server/data.json`, `server/databank.mjs` en `server/index.mjs` niet.
- Voer geen git-commando's uit en verwijder geen bestanden.
- Schrijf geen voorspellingen en beantwoord geen reflectievragen uit `OPDRACHT.md` of `README.md`, ook niet in het verslag. Die zijn voor de student.
- Schrijf de queries uit deel 1 en 2 niet voor de student. Leg hoogstens uit waar hij kan zoeken (de Docs, autocomplete, het schema).
