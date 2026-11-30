// Het profielscherm met de GraphQL-API: één request naar /graphql.
// De pagina stuurt de variabele { "id": "1" } mee: Mary.

// Opdracht 1.2: vul de query aan met de velden die het scherm nodig heeft.
export const PROFIEL_QUERY = /* GraphQL */ `
  query Profiel($id: ID!) {
    person(by: { id: $id }) {
      # TODO 1.2
    }
  }
`;

// Opdracht 1.4: versie 2 van het scherm. Kopieer de velden van je query hierboven en breid ze uit.
export const PROFIEL_QUERY_V2 = /* GraphQL */ `
  query ProfielV2($id: ID!) {
    person(by: { id: $id }) {
      # TODO 1.4
    }
  }
`;

// ---------------------------------------------------------------------------
// Hieronder hoef je niets te wijzigen.
// `haal(url, opties)` is fetch, maar de pagina meet elke request (aantal, bytes, tijd).

export async function laadMetGraphQL(id, { versie2, haal }) {
  const antwoord = await haal('/graphql', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query: versie2 ? PROFIEL_QUERY_V2 : PROFIEL_QUERY, variables: { id } }),
  });
  if (antwoord.errors) {
    throw new Error('De server gaf een fout:\n' + antwoord.errors.map((e) => e.message).join('\n'));
  }

  // Wat het scherm toont. Ontbreekt een veld in je query, dan is het hier undefined.
  const p = antwoord.data.person;
  return {
    naam: p.name,
    posts: p.posts?.map((post) => post.title),
    volgers: p.followers?.map((v) =>
      versie2 ? { naam: v.name, nieuwstePost: v.posts === undefined ? undefined : (v.posts.at(-1)?.title ?? null) } : { naam: v.name },
    ),
  };
}
