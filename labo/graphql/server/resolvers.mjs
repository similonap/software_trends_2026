// De resolvers: voor elk veld een functie die weet waar de data vandaan komt (slide 25).
//
// Elke resolver krijgt vier argumenten: (parent, args, context, info).
//   parent:  het object waar dit veld bij hoort, bv. de post bij Post.author
//   args:    de argumenten van het veld, bv. { last: 3 }
//   context: per request hetzelfde object, met de databankverbinding `db` en de `loaders`
// Velden zonder eigen resolver (zoals name of title) lezen gewoon de property van parent.
import DataLoader from 'dataloader';
import { GraphQLError } from 'graphql';
import { createPubSub } from 'graphql-yoga';

// De server maakt voor elke request nieuwe loaders (zie context in index.mjs).
export function maakLoaders(db) {
  return {
    // Verzamelt alle person.load(id)-aanroepen die tegelijk gebeuren,
    // en haalt die personen op met één databankaanroep (slide 26).
    person: new DataLoader(async (ids) => {
      const personen = await db.personsByIds(ids);
      // DataLoader verwacht de resultaten in dezelfde volgorde als de ids.
      return ids.map((id) => personen.find((p) => p.id === id) ?? null);
    }),
  };
}

const pubSub = createPubSub();

function aanbevelingsdienst() {
  throw new GraphQLError('Aanbevelingsdienst niet bereikbaar');
}

export const resolvers = {
  Query: {
    person: (_, { by }, { db }) => (by.id != null ? db.personById(by.id) : db.personByName(by.name)),
    allPersons: (_, { last }, { db }) => db.allPersons(last),
    allPosts: (_, { last }, { db }) => db.allPosts(last),
  },

  Person: {
    posts: (person, { last }, { db }) => db.postsByAuthor(person.id, last),
    followers: (person, { last }, { db }) => db.followersOf(person.id, last),
    recommendations: () => aanbevelingsdienst(),
    popularity: () => aanbevelingsdienst(),
  },

  Post: {
    author: (post, _, { db }) => db.personById(post.authorId),
    comments: (post, _, { db }) => db.commentsOnPost(post.id),
  },

  Comment: {
    author: (comment, _, { db }) => db.personById(comment.authorId),
  },

  Mutation: {
    createPost: async (_, { authorId, title, body }, { db }) => {
      if (!(await db.personById(authorId))) {
        throw new GraphQLError(`Er is geen persoon met id ${authorId}`);
      }
      const post = {
        id: db.volgendPostId(),
        title,
        body,
        publishedAt: new Date().toISOString().slice(0, 10),
        likes: 0,
        authorId,
      };
      await db.insertPost(post);
      pubSub.publish('newPost', post);
      return post;
    },
    likePost: async (_, { id }, { db }) => {
      const post = await db.likePost(id);
      if (!post) throw new GraphQLError(`Er is geen post met id ${id}`);
      return post;
    },
  },

  Subscription: {
    newPost: {
      subscribe: () => pubSub.subscribe('newPost'),
      resolve: (post) => post,
    },
  },
};
