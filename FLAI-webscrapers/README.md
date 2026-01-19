# FLAI_Webscrapers

This project consists of folders for each individual webscraper and its related files

---

## Prerequisites
Before you begin, make sure you have the following installed on your system:
- [Anaconda](https://www.anaconda.com/products/distribution) (for Python environment management)

---

## Methodology
- Social Media Sources: Currently, we have only developed webscraper scripts for Reddit, but a promising social platform to gather data from is X, as many people share real time updates and get their news from X.

- Time frames: The scraper can be adjusted accordingly to scrape posts from past week, month, year, or all time.

- Flood related needs of stakeholders: The currend model scrapes all posts gathered using targeted subreddit searches, custom queries, direct keyword matching, and fuzzy keyword matching

- Data analysis plan: Currently, once the script gathers post information, we feed into OpenAI's GPT models for summary and analysis. The prompts can be adjusted as needed for certain data analysis operations.

---

## Setup

### 1. Create and Activate the Conda Environment

```sh
conda create --name flai_scrapers python=3.12
conda activate flai_scrapers
```

### 2. Install Dependencies

Navigate to the `FLAI-webscrapers` directory and run:

```sh
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the `FLAI-webscrapers` directory and add the following environment variables:

```
# Reddit
REDDIT_CLIENT_ID={your reddit client id}
REDDIT_CLIENT_SECRET={your reddit client secret key}
REDDIT_USERNAME={your reddit username}
REDDIT_PASSWORD={your reddit password}

# OpenAI 
OPENAI_API_KEY={your OpenAI API Key}
```

- Vist the [Reddit Portal](https://www.reddit.com/register/) to create a reddit account to get a username and password
- Visit the [Reddit Developer Portal](https://www.reddit.com/prefs/apps) to create an app instance
    - At the bottom of the page, click `Create App` or `Create Another App`
    - Fill out the form
        - Name: Something like `FloodScraper`
        - App Type: Choose `Script`
        - Description: `Optional`
        - About URL: `Optional (leave blank)`
        - Redirect URL: Set to `http://localhost:8080` (this is required but unused for `script` applications)
        - Click `Create App`
    - Copy Credentials 
        - Client ID - string just under add name (top left)
        - Client Secret - labeled directly as `secret`
        - Reddit Username - Your account name
        - Reddit Password - Your login password (used in script to initalize client, not exposed to Reddit's API)

### 4. Run script

Navigate to the `reddit` directory and run:

```sh
python main.py
```

---

## Future Improvements

### 1. Preprocess Data Before Feeding to LLM

- Could use [Microsoft's markdown converter](https://github.com/microsoft/markitdown) to convert scraped text files to markdown format to make them more machine readable before feeding into LLM
- Goal is to get scraped data in `.md` or `.json` (structured) format as compared to a `.txt` (unstructured) for more efficient tokenization

### 2. Improve Filtering
- Use a more sophisticated method to filtering results besides direct keyword and fuzzy matching before feeding into LLM to reduce API costs

### 3. Expansion Into Other Platforms
- Get more comprehensive data for analysis by expanding this logic into other social platforms (X, Facebook, Instagram, etc.)

--- 

## License
This project is provided for academic and research purposes.