### Reddit Webscraper that writes reddit flood converstations to comments.txt ###

# Import necessary libraries
from dotenv import load_dotenv
import json
import os 
import re
import time

# Python Reddit API wrapper (PRAW)
import praw # Reddit API python wrapper
import prawcore # PRAW core exceptions
from praw.exceptions import RedditAPIException
from rapidfuzz import fuzz # Fuzzy string matching for filtering results

# OpenAI + Pydantic
from openai import OpenAI
from pydantic import BaseModel, ValidationError

# Utils
from utils import make_request_with_backoff, CostTracker

# Initialize cost tracker
cost_tracker = CostTracker()

# Load environment variables
load_dotenv()

# Initialize Reddit API Client
reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
    user_agent="flood_scraper/0.1 by " + os.getenv("REDDIT_USERNAME"),
    username=os.getenv("REDDIT_USERNAME"),
    password=os.getenv("REDDIT_PASSWORD"),
)

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Create output directory if it doesn't exist
OUTPUT_DIR = './scraped_comments'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Define and clear post_ids.txt file for logging - helpful when refining search queries to only get relevant posts
print("Clearing post_ids.txt file...")
with open('post_ids.txt', 'w', encoding='utf-8') as f:
    f.write('')
print("Complete.\n")

# Counter for incremental file naming
article_counter = 0

# Define subreddits to scrape
SUBREDDITS = [
    # Preparedness, survival, and self-reliance
    "preppers", "Survival", "homestead", "simpleliving", "bugout",

    # Post-flood recovery and practical advice
    "HomeImprovement", "DIY", "Insurance", "legaladvice",

    # Niche or low-traffic but topical
    "naturaldisasters", "emergencyservices",

    # Topic-specific subreddits
    "weather", "meteorology", "urbanplanning", "PublicHealth", "PublicPolicy",
]

# Define flood-related keywords for filtering out posts
HAZARD = [
    "flood", "flooding", "flash flood", "river flood", "storm surge",
    "flood stage", "crest", "hydrograph", "inundation"
]
 
AUTHORITIES = [
    "NWS", "NOAA", "FEMA", "USACE", "EMA", "emergency management",
    "sheriff", "county", "city", "DOT", "ALDOT", "TxDOT"  # tailor per region
]
 
CHANNELS = [
    "Wireless Emergency Alert", "WEA", "CodeRED", "Nixle", "Everbridge",
    "sirens", "robocall", "SMS", "text alert", "push alert",
    "TV", "radio", "NOAA weather radio", "app", "Facebook", "Twitter", "X"
]
 
TRUST_SENTIMENT = [
    "trust", "trustworthy", "credible", "reliable", "accuracy",
    "overreact", "cry wolf", "false alarm", "alarm fatigue",
    "don’t trust", "conflicting", "mixed messages"
]
 
CLARITY_TERMS = [
    "confusing", "unclear", "plain language", "too technical", "jargon",
    "\"100-year flood\"", "return period", "watch vs warning", "advisory vs warning"
]
 
TIMELINESS = [
    "late", "too late", "delayed", "on time", "early", "no warning", "didn’t get alert"
]
 
INFO_NEEDS = [
    "road closures", "which roads", "evacuation routes", "shelter locations",
    "sandbag locations", "real-time water levels", "gauge", "river level",
    "map", "dashboard", "visualization"
]
 
ACCESSIBILITY = [
    "Spanish", "Chinese", "Vietnamese", "translation", "bilingual",
    "accessible", "ADA", "screen reader"
]

# Combined and deduplicated list for broad matching
KEYWORDS = list(set(
    HAZARD + AUTHORITIES + CHANNELS + TRUST_SENTIMENT + CLARITY_TERMS + TIMELINESS + INFO_NEEDS + ACCESSIBILITY
))

# Define custom searches for specific flood-related topics
SEARCHES = [
    # General experience + impact
    "how flooding affected my family",
    "I lost everything in a flood",
    "what to do after your home floods",
    "flood damage recovery advice",
    "cleaning up after a flood",
    
    # Needs during flood
    "stuck in house during flood",
    "no power during flood",
    "needed rescue during flood",
    "couldn't evacuate flood",
    "how I survived the flood",
    
    # Needs before flood
    "I wasn't prepared for the flood",
    "wish I had before the flood",
    "how to prepare for a flood",
    "flood emergency checklist",
    "what to pack in flood evacuation",

    # Aftermath and recovery needs
    "insurance denied flood claim",
    "FEMA flood assistance experience",
    "mental health after flood",
    "how to get help after flood",
    "rebuilding after flood",
    
    # Community-level impact
    "our neighborhood flooded",
    "we lost our home in the flood",
    "volunteers helped us during flood"
]


def is_relevant(post, matchThresh=2, fuzzyThresh=75, query="flood flooding floodwater storm damage disaster rescue evacuation water damage recovery cleanup insurance relief"):
    """
    Check if post is relevant to flood-related keywords to filter out irrelevant posts

    Args:
        post: Reddit post object
        query: Query string for fuzzy string matching
        matchThresh: Threshold for minimum keyword matches
        fuzzyThresh: Threshold for fuzzy string matching score

    Returns:
        True if post is relevant to flood-related keywords and/or fuzzy string matching
    """
    text = f"{post.title} {post.selftext}".lower()

    # Filter by keyword matches
    matches = sum(1 for keyword in KEYWORDS if keyword in text)

    if matches < matchThresh:
        return False

    # Filter by fuzzy string matching
    score = max(
        fuzz.partial_ratio(query, text),
        fuzz.token_sort_ratio(query, text),
        fuzz.token_set_ratio(query, text)
    )
    if score < fuzzyThresh:
        return False

    return True


def llm_filter(text, max_characters=1250, prompt_path='prompts/filter.txt'):
    """
    Filter text using LLM to remove irrelevant content
    
    Args:
        text: Text to filter
        max_characters: Maximum number of characters to allow in the text
    
    Returns:
        Filtered text
    """
    
    # Define boolean structured output schema
    class BooleanOutput(BaseModel):
        is_relevant: bool
        reasoning: str
    
    # Load prompt
    with open(prompt_path, 'r', encoding='utf-8') as f:
        prompt = f.read()

    # Format prompt with text
    prompt = prompt.format(post_text=text[:max_characters])

    # Make request
    try:
        response = make_request_with_backoff(
            client=client,
            model="gpt-4.1-nano",
            messages=[{"role": "user", "content": prompt}],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "filter_text",
                        "description": "Filter text to remove irrelevant content.",
                        "parameters": BooleanOutput.model_json_schema()
                    }
                }
            ],
            tool_choice={
                "type": "function",
                "function": {
                    "name": "filter_text"
                }
            }
        )

        cost_tracker.track_cost(input_tokens=response.usage.prompt_tokens, output_tokens=response.usage.completion_tokens)
        return BooleanOutput.model_validate_json(response.choices[0].message.tool_calls[0].function.arguments).is_relevant

    except ValidationError as e:
        print(f"Validation error: {e}")
        return False

    except Exception as e:
        print(f"Unexpected error: {e}")
        return False


def get_post_ids(search_limit=5, sub_limit=15):
    """
    Get post ids from custom searched and predefined subreddits

    Args:
        limit: Number of posts to scrape from each search and subreddit

    Returns:
        Set of post ids
    """
    post_ids = set() # By default, set prevents duplicates

    # Get post ids from custom searches
    print(f"Fetching post id's from custom searches (search list length = {len(SEARCHES)})...")
    for search in SEARCHES:
        # Log search to post_ids.txt
        with open('post_ids.txt', 'a', encoding='utf-8') as f:
            f.write(f'\nSearch: {search}\n')

        # Retry API calls in case of errors
        while True:
            try:
                # Iterate over custom searches
                for post in reddit.subreddit('all').search(search, sort="relevance", limit=search_limit):
                    # If post is relevant, log to post_ids.txt and add to post_ids set
                    if is_relevant(post=post, matchThresh=1, fuzzyThresh=75, query=search):
                        with open('post_ids.txt', 'a', encoding='utf-8') as f:
                            f.write(f'\t{post.id}\n')
                        post_ids.add(post.id)

                break # Break out of retry loop if successful

            except RedditAPIException as e:
                print(f'\tRate limit exceeded. Sleeping for {e.sleep_seconds} seconds...')
                time.sleep(e.sleep_seconds) # Sleep for rate limit duration
            except prawcore.exceptions.PrawcoreException as e:
                print(f'\tReddit API error: {e} - search: {search}')
                break # Break out of retry loop on non-retryable error
            except Exception as e:
                print(f'\tSkipped search "{search}" due to error: {e}')
                break # Break out of retry loop on non-retryable error

    print("Complete.\n")

    # Get post ids from predefined subreddits
    print(f"Fetching relevant post id's from predefined subredits (subreddit length = {len(SUBREDDITS)})...")
    for sub in SUBREDDITS:
        # Log subreddit to post_ids.txt
        with open('post_ids.txt', 'a', encoding='utf-8') as f:
            f.write(f'\nSubreddit: {sub}\n')

        while True:
            try:
                # Iterate over custom subreddits
                for post in reddit.subreddit(sub).search("flood OR flooding OR flood damage OR flood preparedness OR flood impact OR flood recovery", sort="relevance", limit=sub_limit):
                    # If post is relevant, log to post_ids.txt and add to post_ids set
                    if is_relevant(post=post, matchThresh=1, fuzzyThresh=15):
                        with open('post_ids.txt', 'a', encoding='utf-8') as f:
                            f.write(f'\t{post.id}\n')
                        post_ids.add(post.id)

                break # Break infinite loop

            except RedditAPIException as e:
                print(f'\tRate limit exceeded. Sleeping for {e.sleep_seconds} seconds...')
                time.sleep(e.sleep_seconds) # Sleep for rate limit duration
            except prawcore.exceptions.PrawcoreException as e:
                print(f'\tReddit API error: {e} - subreddit: {sub}')
                break # Break infinite loop
            except Exception as e:
                print(f'\tSkipped subreddit "{sub}" due to error: {e}')
                break # Break infinite loop

    print("Complete.\n")

    # Return list of ids
    print(f'\nFetched {len(post_ids)} posts.\n')
    return post_ids


def scrape_posts(post_ids, comment_limit=10):
    """
    Scrape post ids for comments and output to /scraped_comments/{filename}.txt

    Args: 
        post_ids: Set of post ids
        comment_limit: Number of comments to scrape from each post

    Returns:
        None
    """
    post_counter = 0
    total_comments = 0

    # Iterate over gathered posts
    length = len(post_ids)
    for i,pid in enumerate(post_ids):
        while True: 
            try: 
                print(f"\nExtracting comments from post id: {pid} ({i+1}/{length})")

                # Get all comments for each post
                post = reddit.submission(id=pid)
                post.comments.replace_more(limit=comment_limit) # `Comment_limit` comments expanded

                # Get comments in list format
                comments_list = [c.body for c in post.comments.list()[:comment_limit]] # Get first `Comment_limit` comments

                # Skip if less than 5 comments
                if len(comments_list) < 5:
                    print(f"Post {pid} has less than 5 comments, skipping...")
                    break # Break infinite loop

                # Clean text
                post_text, post_title, comments = clean_text(title=post.title, text=post.selftext, comment_list=comments_list)

                # Filter post using LLM
                formatted_text = f"{post_title}:{post_text}"
                for i in range(5):
                    formatted_text += f"Comment {i+1}: {comments_list[i]}\n"
                llm_filter_res = llm_filter(text=formatted_text)
                print(f"LLM filter result: {llm_filter_res}")
                if not llm_filter_res:
                    print(f"Post {pid} is not relevant, skipping...")
                    break # Break infinite loop

                # Create filename with incremental counter and id
                filename = f"{post_counter}-{pid}.json"
                filepath = os.path.join(OUTPUT_DIR, filename)

                # Write post title and comments to file
                output = {
                    'post_id': pid,
                    'post_title': post_title,
                    'text': post_text,
                    'comments': comments
                }
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(output, f, indent=4)
                
                post_counter += 1
                total_comments += len(comments)
                print(f"Completed article {post_counter} - {pid} with {len(comments)} comments.\n")

                break # Break infinite loop

            except RedditAPIException as e:
                print(f'\tRate limit exceeded. Sleeping for {e.sleep_seconds} seconds...')
                time.sleep(e.sleep_seconds)
            except prawcore.exceptions.PrawcoreException as e:
                print(f'\tReddit API error: {e}')
                break # Break infinite loop
            except Exception as e:
                print(f'\tSkipped post id {pid} ({i+1}/{length}) due to error: {e}')
                break # Break infinite loop

    print(f"\nCompleted processing {post_counter} posts with {total_comments} total comments.")


def clean_text(title, text, comment_list):
    """
    Clean text by removing links, emojis, special/unicode characters, and normalizing whitespace
    """

    # Encode and normalize
    post_text = text.encode('utf-8').decode('utf-8')
    post_title = title.encode('utf-8').decode('utf-8')
    comments = [comment.encode('utf-8').decode('utf-8') for comment in comment_list]

    # Remove links and emojis
    post_text = re.sub(r'https?://\S+', '', post_text)
    post_text = re.sub(r':\S+:', '', post_text)
    post_title = re.sub(r'https?://\S+', '', post_title)
    post_title = re.sub(r':\S+:', '', post_title)
    comments = [re.sub(r'https?://\S+', '', comment) for comment in comments]
    comments = [re.sub(r':\S+:', '', comment) for comment in comments]

    special_chars = [
        '\n',
        '\r',
        '\t',
        '\u2019',
        '\u2026',
        '\u201d',
        '\u00a0',
        '\u201c',
        '\u200b',
        '\u200e',
        '\u200f',
        '\ufeff',
        '\0x9d'
        '[**original post**]'
        '&#x200b;'
    ]

    # Remove special/unicode characters and normalize whitespace
    for char in special_chars:
        post_text = post_text.replace(char, ' ')
        post_title = post_title.replace(char, ' ')
        comments = [comment.replace(char, ' ') for comment in comments]

    # Remove any non-printable or unusual punctuation characters
    post_text = re.sub(r'[^\x20-\x7E]+', ' ', post_text)
    post_title = re.sub(r'[^\x20-\x7E]+', ' ', post_title)
    comments = [re.sub(r'[^\x20-\x7E]+', ' ', comment) for comment in comments]

    # Collapse multiple spaces
    post_text = re.sub(r'\s+', ' ', post_text)
    post_title = re.sub(r'\s+', ' ', post_title)
    comments = [re.sub(r'\s+', ' ', comment) for comment in comments]

    # Lowercase all text
    post_text = post_text.lower().strip()
    post_title = post_title.lower().strip()
    comments = [comment.lower().strip() for comment in comments]

    return post_text, post_title, comments


def main():
    """
    Main function to scrape post ids and comments
    """
    print("Please run main.py to scrape post ids and comments")
    print("scrape_comments.py is a helper utility script for main.py")


# If not imported as module, run main()
if __name__ == "__main__":
    main()
