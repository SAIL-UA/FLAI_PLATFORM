# Import dependencies
import json

# Declare file paths
INPUT_LEAF = '../outputs/leaf.json'
INPUT_MIDDLE_LAYER = '../outputs/middle_layer.json'
INPUT_SUPERCLASS = '../outputs/superclass.json'
OUTPUT_LEAF = '../outputs/gov/filtered_leaf.json'
OUTPUT_MIDDLE_LAYER = '../outputs/gov/filtered_middle_layer.json'
OUTPUT_SUPERCLASS = '../outputs/gov/filtered_superclass.json'


def split_government_data(input_file, output_file):
    with open(input_file, 'r') as f:
        data = json.load(f)
    filtered_data = []
    for item in data:
        if item.get('type') == 'government_document' or item.get('source_type') == 'government_document':
            filtered_data.append(item)

    with open(output_file, 'w') as f:
        json.dump(filtered_data, f, indent=4)


# If not imported as a module, run main
if __name__ == "__main__":
    split_government_data(INPUT_LEAF, OUTPUT_LEAF)
    split_government_data(INPUT_MIDDLE_LAYER, OUTPUT_MIDDLE_LAYER)
    split_government_data(INPUT_SUPERCLASS, OUTPUT_SUPERCLASS)
