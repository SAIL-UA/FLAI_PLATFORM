# Import dependencies
import os
import re
import requests
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# File to store all link
MASTER_LINKS_FILE = "master_links.txt"


def safe_filename(query):
    """
    Convert a query string into a safe filename by removing or replacing 
    characters that are not allowed in filenames.
    """
    safe_query = re.sub(r'[^\w\s-]', '', query).strip()
    safe_query = safe_query.replace(' ', '_')
    return safe_query


def load_master_links(master_file):
    """
    Load a set of previously scraped links from the master file.
    """
    if os.path.exists(master_file):
        with open(master_file, "r", encoding="utf-8") as f:
            try:
                links = json.load(f)
                return set(links)
            except json.JSONDecodeError:
                print("Master file exists but is empty or invalid. Starting with an empty set.")
                return set()
    else:
        return set()


def save_master_links(master_links, master_file):
    """
    Save the master set of links to the master file.
    """
    with open(master_file, "w", encoding="utf-8") as f:
        json.dump(list(master_links), f, indent=2, ensure_ascii=False)


def google_search(query, num_results):
    """
    Perform a Google Custom Search for the given query and return up to num_results results.
    
    Args:
      query (str): The search query.
      num_results (int): Total number of results to retrieve.
      
    Returns:
      list: A list of result items (each is a dict from the API response).
    """
    URL = 'https://www.googleapis.com/customsearch/v1'
    all_results = []
    results_per_request = 10  # Maximum allowed per request by the API

    def get_results(start_index):
        params = {
            'key': os.getenv("GOOGLE_SEARCH_ENGINE_API_KEY"),
            'cx': os.getenv("GOOGLE_SEARCH_ENGINE_ID"),
            'q': query,
            'num': results_per_request,
            'start': start_index,
        }
        response = requests.get(URL, params=params)
        # If good request, return data
        if response.status_code == 200:
            data = response.json()
            return data.get('items', [])
        
        # If bad request, print error and return empty list
        else:
            print(f"Error {response.status_code} for query '{query}': {response.text}")
            return []

    start_index = 1  # Google Custom Search indexing starts at 1
    while len(all_results) < num_results:
        results_batch = get_results(start_index)
        if not results_batch:
            break  # No more results available
        all_results.extend(results_batch)
        start_index += results_per_request

    # Trim the list if more results were fetched than needed.
    final_results = all_results[:num_results]
    return final_results


def main():
    # List of significant flood years to query
    flood_years = [
    "1929",  # Major flood prompted early flood control discussion
    "1935",  # Historic downtown flood; led to creation of flood control infrastructure
    "1949",  # Major Buffalo Bayou flood
    "1979",  # Tropical Storm Claudette – 43 inches of rain
    "1994",  # San Jacinto River flood – 22 deaths
    "2001",  # Tropical Storm Allison – $9 billion in damages
    "2008",  # Hurricane Ike – storm surge + rainfall
    "2015",  # Memorial Day Flood
    "2016",  # Tax Day Flood
    "2017",  # Hurricane Harvey – over 50 inches of rain
    "2019",  # Tropical Storm Imelda – second-worst since Harvey
]

    # Load the master links set to prevent duplicate scraping.
    master_links = load_master_links(MASTER_LINKS_FILE)

    # Directory where the year-specific JSON files will be stored.
    output_dir = "search_results"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Number of search results to retrieve per year.
    num_results_per_query = 50

    # Loop through each specified flood year.
    for year in flood_years:
        query = f"houston flood {year}"
        print(f"\nQuerying: {query}")
        results = google_search(query, num_results_per_query)

        # Filter out results with links that are already in our master_links set.
        unique_results = []
        for item in results:
            link = item.get("link")
            if link and link not in master_links:
                unique_results.append(item)
                master_links.add(link)
            else:
                if link:
                    print(f"Skipping duplicate link: {link}")

        # Label the JSON file with the safe version of the query.
        safe_query = safe_filename(query)
        output_file = os.path.join(output_dir, f"{safe_query}_search_results.json")
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(unique_results, f, indent=2, ensure_ascii=False)
        print(f"Saved {len(unique_results)} unique results for '{query}' to {output_file}")

    # Update the master links file.
    save_master_links(master_links, MASTER_LINKS_FILE)
    print(f"\nUpdated master links file with {len(master_links)} total unique links.")

if __name__ == '__main__':
    main()
