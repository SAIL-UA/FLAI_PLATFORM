# Import modules from other files
from clear_outfolder import clear_output_directory
from scrape_comments import get_post_ids, scrape_posts
from summarize_comments import summarize_comments, write_summarization_to_file, get_post_id

# Define constants
POST_PER_SEARCH = 15
POST_PER_SUBREDDIT = 15
COMMENTS_PER_POST = 100


def main():
    """
    Main function to run webscraping functions
    1. Clear output directory
    2. Get post ids
    3. Scrape comments and save to /scraped_comments/{filename}.txt
    4. Use LLM to summarize comments for each posts
    4. Print completion message
    """

    # Clear output directory
    clear_output_directory()

    # Get post ids
    post_ids = get_post_ids(search_limit=POST_PER_SEARCH, sub_limit=POST_PER_SUBREDDIT)

    # Scrape comments
    input(f"\nFound {len(post_ids)} posts. Press Enter to continue to scraping...")
    scrape_posts(post_ids=post_ids, comment_limit=COMMENTS_PER_POST)

    # # Summarize comments and write to output file
    # input(f"\nScraped {len(post_ids)} posts. Press Enter to continue to LLM analysis...")
    # # Commented out for non summary use
    # write_analysis_to_file()
    # input(f"\nLLM analysis complete. Press Enter to exit...")
    
# Run main if not imported as module
if __name__ == "__main__":
    main()
