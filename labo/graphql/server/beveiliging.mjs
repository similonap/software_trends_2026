// Beveiliging van de GraphQL-server (slide 41 en 43).
// Pas de drie instellingen aan in deel 3.4. De server herstart vanzelf als je dit bestand bewaart.
import { GraphQLError, Kind, NoSchemaIntrospectionCustomRule } from 'graphql';

// Hoe diep mag een query genest zijn? Infinity betekent: geen limiet.
export const MAX_DIEPTE = Infinity;

// Mag de foutmelding een suggestie geven, zoals: Did you mean "name"?
export const SUGGESTIES = true;

// Mag een client het schema opvragen met __schema en __type (introspectie)?
export const INTROSPECTIE = true;

// ---------------------------------------------------------------------------
// Hieronder hoef je niets te wijzigen.

// Een validatieregel: die loopt vóór de uitvoering, net als de controles van het schema.
// Ze berekent hoe diep de query genest is, en weigert hem als hij te diep is.
// Voorbeeld: { allPosts { author { name } } } is 3 niveaus diep.
function dieptelimiet(context) {
  const fragmenten = Object.fromEntries(
    context
      .getDocument()
      .definitions.filter((d) => d.kind === Kind.FRAGMENT_DEFINITION)
      .map((d) => [d.name.value, d]),
  );

  function diepte(selectionSet, bezocht) {
    if (!selectionSet) return 0;
    let max = 0;
    for (const selectie of selectionSet.selections) {
      if (selectie.kind === Kind.FIELD) {
        // Introspectie (__schema, __type) telt niet mee: anders werkt GraphiQL niet meer.
        if (selectie.name.value.startsWith('__')) continue;
        max = Math.max(max, 1 + diepte(selectie.selectionSet, bezocht));
      } else if (selectie.kind === Kind.INLINE_FRAGMENT) {
        max = Math.max(max, diepte(selectie.selectionSet, bezocht));
      } else if (selectie.kind === Kind.FRAGMENT_SPREAD) {
        // Een fragment telt mee alsof zijn velden hier staan: anders omzeil je de limiet met fragmenten.
        const naam = selectie.name.value;
        if (bezocht.has(naam) || !fragmenten[naam]) continue;
        max = Math.max(max, diepte(fragmenten[naam].selectionSet, new Set([...bezocht, naam])));
      }
    }
    return max;
  }

  return {
    OperationDefinition(operatie) {
      const d = diepte(operatie.selectionSet, new Set());
      if (d > MAX_DIEPTE) {
        context.reportError(
          new GraphQLError(`Deze query is ${d} niveaus diep. Het maximum is ${MAX_DIEPTE}.`, { nodes: [operatie] }),
        );
      }
    },
  };
}

// Extra validatieregels voor de server.
export const extraRegels = [dieptelimiet, ...(INTROSPECTIE ? [] : [NoSchemaIntrospectionCustomRule])];
