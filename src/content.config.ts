import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// Staff-editable content. Each file in these folders is one entry.
const jobs = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/jobs' }),
  schema: z.object({
    title: z.string(),
    location: z.string(),
    type: z.string(),
    open: z.boolean().default(true),
    example: z.boolean().default(false),
  }),
});

const news = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/news' }),
  schema: z.object({ title: z.string(), outlet: z.string(), date: z.coerce.date(), url: z.string().url() }),
});

export const collections = { jobs, news };
