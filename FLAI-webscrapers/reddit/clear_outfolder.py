import os
import shutil


def clear_output_directory(output_dir='./scraped_comments'):
    """
    Safely clear the output directory of all files.
    
    Args:
        output_dir (str): Path to the directory to clear. Defaults to './scraped_comments'
    """
    print(f'Clearing {output_dir}...')

    if os.path.exists(output_dir):
        # Remove all files in the directory
        for filename in os.listdir(output_dir):
            file_path = os.path.join(output_dir, filename)
            try:
                if os.path.isfile(file_path):
                    os.unlink(file_path)
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
                print(f'\tDeleted: {file_path}')
            except Exception as e:
                print(f'\tError deleting {file_path}: {e}')
    else:
        # Create the directory if it doesn't exist
        print(f'\t{output_dir} does not exist - check current shell directory')

    print('Complete.\n')

    
if __name__ == "__main__":
    # When run directly, clear the default output directory
    clear_output_directory()
