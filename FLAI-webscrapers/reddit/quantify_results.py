import pandas as pd
import json
import os

# --- SETTINGS ---

# Define the input file that your 'step2_categorize_comments.py' script creates
INPUT_FILE = "thematic_results_CATEGORIZED.jsonl"

# This dictionary MUST match the themes in your categorize script
THEME_MAP = {
    1: "Trust_Credibility",
    2: "Info_Quality",
    3: "Clarity_Jargon",
    4: "Needs_PreFlood",
    5: "Needs_DuringFlood",
    6: "Needs_PostFlood",
    7: "Reported_Behavior",
    -1: "ERROR" # This is how we defined errors
    # Note: Theme 0 is no longer included
}

# -----------------

def load_data():
    """
    Loads the JSONL file into a pandas DataFrame.
    """
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Input file '{INPUT_FILE}' not found.")
        print("Please run 'step2_categorize_comments.py' first to generate the results.")
        return None

    data = []
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            for line in f:
                data.append(json.loads(line))
    except json.JSONDecodeError as e:
        print(f"Error reading {INPUT_FILE}. File might be corrupted or empty.")
        print(f"Details: {e}")
        return None
    
    if not data:
        print("No data found in the results file.")
        return None

    return pd.DataFrame(data)

def main():
    """
    Main function to load, analyze, and quantify the thematic analysis results.
    """
    print(f"Loading data from {INPUT_FILE}...")
    df = load_data()

    if df is None:
        print("Exiting.")
        return

    print(f"Successfully loaded {len(df)} total relevant comments.\n")

    # --- Data Cleaning & Mapping ---
    
    if 'theme_id' not in df.columns:
        print("Error: 'theme_id' column not found. Check your analysis script.")
        return

    # Map the theme ID number to its human-readable name
    df['theme_name'] = df['theme_id'].map(THEME_MAP)
    
    # Define the "noise" codes that we don't want in our analysis
    noise_themes = ['ERROR']
    
    # Create a new DataFrame that *excludes* the noise codes
    df_filtered = df[~df['theme_name'].isin(noise_themes)]
    
    total_comments = len(df)
    error_comments = total_comments - len(df_filtered)
    relevant_comments = len(df_filtered)

    print("--- Data Overview ---")
    print(f"Total relevant comments processed: {total_comments}")
    print(f"Error comments: {error_comments}")
    print(f"Total valid, categorized comments: {relevant_comments}\n")

    if relevant_comments == 0:
        print("No valid comments found. Cannot generate quantitative results.")
        return

    # --- Quantitative Analysis (The Distribution Results) ---

    # 1. Get the counts of each theme name
    print("--- Thematic Code Counts (Frequency) ---")
    theme_counts = df_filtered['theme_name'].value_counts()
    print(theme_counts.to_string())
    print("\n")

    # 2. Get the percentages of each theme name
    print("--- Thematic Code Percentages (Distribution) ---")
    theme_percentages = df_filtered['theme_name'].value_counts(normalize=True) * 100
    print(theme_percentages.round(2).to_string())
    print("\n")
    
    # --- Qualitative Sample (Example of 'Why') ---
    
    if not theme_counts.empty:
        top_theme_name = theme_counts.index[0]
        top_theme_count = theme_counts.iloc[0]
        
        print(f"--- Sample Comments for Top Theme: '{top_theme_name}' (Count: {top_theme_count}) ---")
        
        top_theme_comments = df_filtered[df_filtered['theme_name'] == top_theme_name]['comments'].head(5)
        
        for i, comment in enumerate(top_theme_comments, 1):
            print(f"{i}. \"{comment.strip()}\"")
    else:
        print("No relevant themes were found to sample quotes from.")

if __name__ == "__main__":
    main()