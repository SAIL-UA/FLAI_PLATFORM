#!/usr/bin/env python3
"""
Script to count the total number of comments in the scraped_comments output directory.
"""

import json
import os
from pathlib import Path

# Output directory where scraped comments are stored
OUTPUT_DIR = './scraped_comments'

def count_comments():
    """
    Count the total number of comments across all JSON files in the output directory.
    
    Returns:
        tuple: (total_comments, total_files, files_processed)
    """
    total_comments = 0
    total_files = 0
    files_processed = 0
    errors = []
    
    # Check if output directory exists
    if not os.path.exists(OUTPUT_DIR):
        print(f"Error: Output directory '{OUTPUT_DIR}' does not exist.")
        return 0, 0, 0
    
    # Get all JSON files in the output directory
    output_path = Path(OUTPUT_DIR)
    json_files = list(output_path.glob('*.json'))
    total_files = len(json_files)
    
    if total_files == 0:
        print(f"No JSON files found in '{OUTPUT_DIR}' directory.")
        return 0, 0, 0
    
    print(f"Found {total_files} JSON file(s) in '{OUTPUT_DIR}' directory.\n")
    
    # Process each JSON file
    for json_file in json_files:
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            # Count comments in this file
            if 'comments' in data and isinstance(data['comments'], list):
                comment_count = len(data['comments'])
                total_comments += comment_count
                files_processed += 1
                print(f"  {json_file.name}: {comment_count} comments")
            else:
                print(f"  {json_file.name}: No 'comments' field found or not a list")
                errors.append(json_file.name)
                
        except json.JSONDecodeError as e:
            print(f"  {json_file.name}: JSON decode error - {e}")
            errors.append(json_file.name)
        except Exception as e:
            print(f"  {json_file.name}: Error - {e}")
            errors.append(json_file.name)
    
    # Print summary
    print(f"\n{'='*60}")
    print(f"Summary:")
    print(f"  Total files found: {total_files}")
    print(f"  Files processed successfully: {files_processed}")
    print(f"  Files with errors: {len(errors)}")
    print(f"  Total comments: {total_comments}")
    print(f"{'='*60}")
    
    if errors:
        print(f"\nFiles with errors: {', '.join(errors)}")
    
    return total_comments, total_files, files_processed


def main():
    """
    Main function to run the comment counting script.
    """
    print("Counting comments in scraped_comments directory...\n")
    count_comments()


if __name__ == "__main__":
    main()

