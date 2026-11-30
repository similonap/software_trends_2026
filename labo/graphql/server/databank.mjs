// Een nagebootste databank, met de data uit data.json in het geheugen.
//
// Net als bij een echte databank kost elke aanroep tijd: hier MS_PER_AANROEP milliseconden.
// Elke request krijgt één eigen verbinding, en op één verbinding lopen de aanroepen na elkaar.
// Zo zie je in de tijd hoeveel aanroepen een request deed.
//
// Elke aanroep wordt geteld en gelogd als SQL, zodat je in terminal 1 ziet wat er gebeurt.
import { readFileSync } from 'node:fs';

const MS_PER_AANROEP = 2;

const data = JSON.parse(readFileSync(new URL('./data.json', import.meta.url), 'utf8'));
const { persons, posts, comments, follows } = data;

const wacht = (ms) => new Promise((klaar) => setTimeout(klaar, ms));
const laatste = (lijst, last) => (last == null ? lijst : last <= 0 ? [] : lijst.slice(-last));
const lijstSql = (ids) => ids.map((id) => `'${id}'`).join(', ');

// Maakt een verbinding voor één request.
export function verbind() {
  let rij = Promise.resolve();
  const verbinding = {
    aanroepen: 0,
    sql: [],
  };

  // Voert één aanroep uit: na de vorige, met wat vertraging, en geteld.
  function aanroep(sql, werk) {
    const resultaat = rij.then(async () => {
      verbinding.aanroepen++;
      verbinding.sql.push(sql);
      await wacht(MS_PER_AANROEP);
      return structuredClone(werk());
    });
    rij = resultaat.catch(() => {});
    return resultaat;
  }

  return Object.assign(verbinding, {
    personById: (id) =>
      aanroep(`SELECT * FROM persons WHERE id = '${id}'`, () => persons.find((p) => p.id === id) ?? null),

    personByName: (name) =>
      aanroep(`SELECT * FROM persons WHERE name = '${name}'`, () => persons.find((p) => p.name === name) ?? null),

    personsByIds: (ids) =>
      aanroep(`SELECT * FROM persons WHERE id IN (${lijstSql(ids)})`, () => persons.filter((p) => ids.includes(p.id))),

    allPersons: (last) =>
      aanroep(`SELECT * FROM persons${last != null ? ` (laatste ${last})` : ''}`, () => laatste(persons, last)),

    allPosts: (last) =>
      aanroep(`SELECT * FROM posts${last != null ? ` (laatste ${last})` : ''}`, () => laatste(posts, last)),

    postById: (id) =>
      aanroep(`SELECT * FROM posts WHERE id = '${id}'`, () => posts.find((p) => p.id === id) ?? null),

    postsByAuthor: (authorId, last) =>
      aanroep(`SELECT * FROM posts WHERE author_id = '${authorId}'${last != null ? ` (laatste ${last})` : ''}`, () =>
        laatste(posts.filter((p) => p.authorId === authorId), last),
      ),

    followersOf: (personId, last) =>
      aanroep(
        `SELECT persons.* FROM follows JOIN persons ON ... WHERE followed_id = '${personId}'${last != null ? ` (laatste ${last})` : ''}`,
        () => {
          const ids = follows.filter(([, gevolgde]) => gevolgde === personId).map(([volger]) => volger);
          return laatste(ids, last).map((id) => persons.find((p) => p.id === id));
        },
      ),

    commentsOnPost: (postId) =>
      aanroep(`SELECT * FROM comments WHERE post_id = '${postId}'`, () => comments.filter((c) => c.postId === postId)),

    commentsOnPosts: (postIds) =>
      aanroep(`SELECT * FROM comments WHERE post_id IN (${lijstSql(postIds)})`, () =>
        comments.filter((c) => postIds.includes(c.postId)),
      ),

    insertPost: (post) =>
      aanroep(`INSERT INTO posts VALUES ('${post.id}', ...)`, () => {
        posts.push(post);
        return post;
      }),

    likePost: (id) =>
      aanroep(`UPDATE posts SET likes = likes + 1 WHERE id = '${id}'`, () => {
        const post = posts.find((p) => p.id === id);
        if (post) post.likes++;
        return post ?? null;
      }),

    volgendPostId: () => `p${posts.length + 1}`,
  });
}
