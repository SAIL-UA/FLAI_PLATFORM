import os

def count_txt_files(base_dir):
    total_count = 0
    # Loop through each item in the base directory.
    for subfolder in os.listdir(base_dir):
        subfolder_path = os.path.join(base_dir, subfolder)
        # Only process directories.
        if os.path.isdir(subfolder_path):
            # List all .txt files in the subfolder.
            txt_files = [f for f in os.listdir(subfolder_path) if f.lower().endswith('.txt')]
            count = len(txt_files)
            total_count += count
            print(f"Subfolder '{subfolder}' contains {count} .txt files.")
    print(f"\nTotal .txt files in '{base_dir}': {total_count}")

if __name__ == '__main__':
    base_dir = "processed_queries_years"
    count_txt_files(base_dir)
