import { NextResponse } from 'next/server';
import OpenAI from 'openai';
import fs from 'fs';
import path from 'path';

// Lazy init so OPENAI_API_KEY is only required at runtime, not at build time
function getOpenAI(): OpenAI {
    const apiKey = process.env.OPENAI_API_KEY;
    if (!apiKey) {
        throw new Error('Missing credentials. Please set the OPENAI_API_KEY environment variable.');
    }
    return new OpenAI({ apiKey });
}

// Paths
const DATA_PATH = path.join(process.cwd(), 'data/posts_embeddings.json');

// Types
interface Post {
    post_id: string;
    post_title: string;
    text: string;
    embedding?: number[];
    score?: number;
    sentiment_counts?: Record<string, number>;
    theme_counts?: Record<string, number>;
    comment_count?: number;
}

// Helper: Cosine Similarity
function cosineSimilarity(a: number[], b: number[]) {
    const dotProduct = a.reduce((sum, val, i) => sum + val * b[i], 0);
    const magnitudeA = Math.sqrt(a.reduce((sum, val) => sum + val * val, 0));
    const magnitudeB = Math.sqrt(b.reduce((sum, val) => sum + val * val, 0));
    if (magnitudeA === 0 || magnitudeB === 0) return 0;
    return dotProduct / (magnitudeA * magnitudeB);
}

// Helper: Load Data (with updated path)
async function loadPosts(): Promise<Post[]> {
    if (!fs.existsSync(DATA_PATH)) {
        console.error(`Data file not found at ${DATA_PATH}`);
        return [];
    }
    const fileContent = fs.readFileSync(DATA_PATH, 'utf-8');
    return JSON.parse(fileContent) as Post[];
}

export async function POST(request: Request) {
    try {
        const body = await request.json();
        const query = body.query;

        if (!query) {
            return NextResponse.json({ error: 'Query is required' }, { status: 400 });
        }

        // 1. Load Data
        const posts = await loadPosts();

        if (posts.length === 0) {
            return NextResponse.json({ posts: [] });
        }

        // 2. Embed Query
        const openai = getOpenAI();
        const queryEmbeddingResponse = await openai.embeddings.create({
            model: "text-embedding-3-small",
            input: query,
        });
        const queryEmbedding = queryEmbeddingResponse.data[0].embedding;

        // 3. Rank Posts
        const scoredPosts = posts.map(post => {
            if (!post.embedding) return { ...post, score: 0 };
            return {
                ...post,
                score: cosineSimilarity(queryEmbedding, post.embedding),
            };
        });

        // Sort by score descending
        scoredPosts.sort((a, b) => (b.score || 0) - (a.score || 0));

        // Get top 10 relevant posts
        const topPosts = scoredPosts.slice(0, 10);

        // Remove embedding vectors from response to save bandwidth
        const responsePosts = topPosts.map(({ embedding, ...rest }) => rest);

        return NextResponse.json({
            posts: responsePosts
        });

    } catch (error) {
        console.error('Search API Error:', error);
        return NextResponse.json({ error: 'Internal Server Error' }, { status: 500 });
    }
}
