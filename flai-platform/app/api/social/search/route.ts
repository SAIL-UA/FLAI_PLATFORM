
import { NextResponse } from 'next/server';
import OpenAI from 'openai';
import fs from 'fs';
import path from 'path';

// Initialize OpenAI client
const openai = new OpenAI({
    apiKey: process.env.OPENAI_API_KEY,
});

// Paths
const DATA_PATH = path.join(process.cwd(), 'data/thematic_results_RELEVANT.jsonl');
const CACHE_PATH = path.join(process.cwd(), 'data/embeddings_cache.json');

// Types
interface Comment {
    post_id: string;
    post_title: string;
    comment: string;
    embedding?: number[];
}

interface SearchResponse {
    summary: string;
    comments: Comment[];
}

// Helper: Cosine Similarity
function cosineSimilarity(a: number[], b: number[]) {
    const dotProduct = a.reduce((sum, val, i) => sum + val * b[i], 0);
    const magnitudeA = Math.sqrt(a.reduce((sum, val) => sum + val * val, 0));
    const magnitudeB = Math.sqrt(b.reduce((sum, val) => sum + val * val, 0));
    return dotProduct / (magnitudeA * magnitudeB);
}

// Helper: Load Data (with caching)
async function loadData() {
    // Check if cache exists
    if (fs.existsSync(CACHE_PATH)) {
        console.log('Loading embeddings from cache...');
        const cacheData = fs.readFileSync(CACHE_PATH, 'utf-8');
        return JSON.parse(cacheData) as Comment[];
    }

    // Load raw data
    console.log('Loading raw data from:', DATA_PATH);
    if (!fs.existsSync(DATA_PATH)) {
        throw new Error(`Data file not found at ${DATA_PATH}`);
    }

    const fileContent = fs.readFileSync(DATA_PATH, 'utf-8');
    const comments: Comment[] = fileContent
        .split('\n')
        .filter(line => line.trim() !== '')
        .map(line => JSON.parse(line));

    // Generate embeddings for all comments (Batch processing recommended)
    console.log(`Generating embeddings for ${comments.length} comments...`);

    // Create chunks of 100 to avoid rate limits / timeouts
    const batchSize = 100;
    for (let i = 0; i < comments.length; i += batchSize) {
        const batch = comments.slice(i, i + batchSize);
        const inputs = batch.map(c => c.comment.replace(/\n/g, ' ')); // Clean text

        const embeddingResponse = await openai.embeddings.create({
            model: "text-embedding-3-small",
            input: inputs,
        });

        embeddingResponse.data.forEach((item, index) => {
            comments[i + index].embedding = item.embedding;
        });
        console.log(`Processed batch ${i} to ${i + batchSize}`);
    }

    // Save to cache
    // Ensure directory exists
    const cacheDir = path.dirname(CACHE_PATH);
    if (!fs.existsSync(cacheDir)) {
        fs.mkdirSync(cacheDir, { recursive: true });
    }
    fs.writeFileSync(CACHE_PATH, JSON.stringify(comments));
    console.log('Embeddings cached.');

    return comments;
}

export async function POST(request: Request) {
    try {
        const body = await request.json();
        const query = body.query;

        if (!query) {
            return NextResponse.json({ error: 'Query is required' }, { status: 400 });
        }

        // 1. Load Data
        const comments = await loadData();

        // 2. Embed Query
        const queryEmbeddingResponse = await openai.embeddings.create({
            model: "text-embedding-3-small",
            input: query,
        });
        const queryEmbedding = queryEmbeddingResponse.data[0].embedding;

        // 3. Rank Comments
        const scoredComments = comments.map(comment => ({
            ...comment,
            score: cosineSimilarity(queryEmbedding, comment.embedding!),
        }));

        // Sort by score descending
        scoredComments.sort((a, b) => b.score - a.score);

        // Get top 3 relevant comments
        const topComments = scoredComments.slice(0, 3);

        // 4. Summarize with LLM
        const commentsText = topComments.map((c, i) => `Comment ${i + 1}: ${c.comment}`).join('\n\n');
        const prompt = `
    Analyze the following reddit comments related to the topic: "${query}".
    Provide a concise summary (max 3 sentences) of the public sentiment and key points raised in these comments.
    Focus on specific needs, emotions, or reported incidents.

    Comments:
    ${commentsText}
    `;

        const completion = await openai.chat.completions.create({
            model: "gpt-4o-mini",
            messages: [
                { role: "system", content: "You are a helpful AI assistant analyzing social media sentiment during a flood disaster." },
                { role: "user", content: prompt }
            ],
            max_tokens: 150,
        });

        const summary = completion.choices[0].message.content || "No summary available.";

        // Return response
        // Remove embedding vectors from response to save bandwidth
        const responseComments = topComments.map(({ embedding, ...rest }) => rest);

        return NextResponse.json({
            summary,
            comments: responseComments
        });

    } catch (error) {
        console.error('Search API Error:', error);
        return NextResponse.json({ error: 'Internal Server Error' }, { status: 500 });
    }
}
