// Het profielscherm met de REST-API: elke resource heeft een eigen URL (slide 8 en 10).
// Deze code is klaar: je hoeft ze niet te wijzigen.
//
// `haal(url)` is fetch, maar de pagina meet elke request (aantal, bytes, tijd).

export async function laadMetRest(id, { versie2, haal }) {
  // Drie requests, tegelijk verstuurd.
  const [persoon, posts, volgers] = await Promise.all([
    haal(`/api/persons/${id}`),
    haal(`/api/persons/${id}/posts`),
    haal(`/api/persons/${id}/followers`),
  ]);
  const laatsteVolgers = volgers.slice(-3);

  // Versie 2: bij elke volger zijn nieuwste post.
  // Pas als de volgers binnen zijn, weten we hun id. Dan volgt per volger nog een request.
  let nieuwste = [];
  if (versie2) {
    const postsPerVolger = await Promise.all(laatsteVolgers.map((v) => haal(`/api/persons/${v.id}/posts`)));
    nieuwste = postsPerVolger.map((lijst) => lijst.at(-1)?.title ?? null);
  }

  // Wat het scherm toont:
  return {
    naam: persoon.name,
    posts: posts.map((p) => p.title),
    volgers: laatsteVolgers.map((v, i) => (versie2 ? { naam: v.name, nieuwstePost: nieuwste[i] } : { naam: v.name })),
  };
}
