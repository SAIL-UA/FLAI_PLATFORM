
import fs from 'fs';
import path from 'path';
import OpenAI from 'openai';
import dotenv from 'dotenv';
import { fileURLToPath } from 'url';

// Load environment variables from root .env
dotenv.config({ path: path.resolve(process.cwd(), '../.env') });

const openai = new OpenAI({
    apiKey: process.env.OPENAI_API_KEY,
});

const SCRAPED_DIR = path.join(process.cwd(), '../FLAI-webscrapers/reddit/scraped_comments');
const ANALYSIS_FILE = path.join(process.cwd(), '../FLAI-webscrapers/reddit/final_themes_with_sentiment.jsonl');
const OUTPUT_FILE = path.join(process.cwd(), 'data/posts_embeddings.json');

interface Post {
    post_id: string;
    post_title: string;
    text: string;
    embedding?: number[];
    sentiment_counts?: Record<string, number>;
    theme_counts?: Record<string, number>;
    comment_count?: number;
}

// Theme ID mapping
const THEME_MAP: Record<number, string> = {
    1: "Trust & Credibility",
    2: "Info Quality",
    3: "Clarity & Jargon",
    4: "Pre-Flood Needs",
    5: "During Flood Needs",
    6: "Post-Flood Needs",
    7: "Reported Behavior"
};

// Sentiment ID mapping (1-5)
const SENTIMENT_MAP: Record<number, string> = {
    1: "Very Negative",
    2: "Negative",
    3: "Neutral",
    4: "Positive",
    5: "Very Positive"
};

async function main() {
    console.log('Starting embedding generation for posts with analysis...');

    if (!process.env.OPENAI_API_KEY) {
        console.error('Error: OPENAI_API_KEY not found in .env.local');
        process.exit(1);
    }

    // 1. Read Analysis Data
    console.log(`Reading analysis data from ${ANALYSIS_FILE}...`);
    if (!fs.existsSync(ANALYSIS_FILE)) {
        console.error(`Error: Analysis file not found: ${ANALYSIS_FILE}`);
        process.exit(1);
    }

    const analysisContent = fs.readFileSync(ANALYSIS_FILE, 'utf-8');
    const analysisLines = analysisContent.trim().split('\n');

    // Aggregate counts per post
    const postStats: Record<string, { sentiment: Record<string, number>, theme: Record<string, number> }> = {};

    for (const line of analysisLines) {
        try {
            const entry = JSON.parse(line);
            const postId = entry.post_id;

            if (!postStats[postId]) {
                postStats[postId] = { sentiment: {}, theme: {} };
            }

            // Aggregate Sentiment
            const sentimentLabel = SENTIMENT_MAP[entry.sentiment_id] || "Unknown";
            postStats[postId].sentiment[sentimentLabel] = (postStats[postId].sentiment[sentimentLabel] || 0) + 1;

            // Aggregate Theme
            const themeLabel = THEME_MAP[entry.theme_id] || "Unknown";
            postStats[postId].theme[themeLabel] = (postStats[postId].theme[themeLabel] || 0) + 1;

        } catch (e) {
            console.warn('Skipping invalid JSON line in analysis file');
        }
    }

    // 2. Read all JSON files for Post Content
    if (!fs.existsSync(SCRAPED_DIR)) {
        console.error(`Error: Directory not found: ${SCRAPED_DIR}`);
        process.exit(1);
    }

    const files = fs.readdirSync(SCRAPED_DIR).filter(f => f.endsWith('.json'));
    console.log(`Found ${files.length} JSON files.`);

    const posts: Post[] = [];

    for (const file of files) {
        const filePath = path.join(SCRAPED_DIR, file);
        try {
            const content = fs.readFileSync(filePath, 'utf-8');
            const data = JSON.parse(content);

            // Validate data
            if (data.post_id && data.post_title && data.text) {
                posts.push({
                    post_id: data.post_id,
                    post_title: data.post_title,
                    text: data.text,
                    sentiment_counts: postStats[data.post_id]?.sentiment || {},
                    theme_counts: postStats[data.post_id]?.theme || {},
                    comment_count: data.comments ? data.comments.length : 0
                });
            } else {
                console.warn(`Skipping ${file}: Missing required fields.`);
            }
        } catch (err) {
            console.error(`Error reading ${file}:`, err);
        }
    }

    console.log(`Parsed ${posts.length} valid posts.`);

    // 3. Generate Embeddings (Reuse if file exists to save cost? For now, regenerate to be safe and simple)
    // We'll embed "Title: <title>\n\nBody: <text>" to capture full context
    const inputs = posts.map(p => `Title: ${p.post_title}\n\nBody: ${p.text}`.replace(/\n+/g, ' ').trim());

    console.log('Sending request to OpenAI API...');

    try {
        const response = await openai.embeddings.create({
            model: "text-embedding-3-small",
            input: inputs,
        });

        console.log(`Received ${response.data.length} embeddings.`);

        // Assign embeddings back to posts
        response.data.forEach((item, index) => {
            posts[index].embedding = item.embedding;
        });

        // 4. Save to file
        const outputDir = path.dirname(OUTPUT_FILE);
        if (!fs.existsSync(outputDir)) {
            fs.mkdirSync(outputDir, { recursive: true });
        }

        fs.writeFileSync(OUTPUT_FILE, JSON.stringify(posts, null, 2));
        console.log(`Saved embeddings and analysis data to ${OUTPUT_FILE}`);

    } catch (error) {
        console.error('Error creating embeddings:', error);
        process.exit(1);
    }
}

main();
