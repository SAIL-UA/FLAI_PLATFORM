# Import dependencies
import json
import random

# Define output file
OUTPUT_FILE = '../outputs/sample.json'
INPUT_FILE = '../outputs/all_leaf.json'
SAMPLE_SIZE = 1000

if __name__ == "__main__":
    # Get max index
    with open(INPUT_FILE, 'r') as f:
        entities = json.load(f)
    max_index = len(entities) - 1

    print(f"Generating random sample of size {SAMPLE_SIZE} in range 0 to {max_index}...")
    # Generate list and output to file
    random_sample = random.sample(range(max_index), SAMPLE_SIZE)
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(random_sample, f, indent=4)

    print(f"Complete. Results saved to {OUTPUT_FILE}.")
