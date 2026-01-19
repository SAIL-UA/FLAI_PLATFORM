import json
from No_1_load_chuck import load_markdown_files, chunk_text
from No_1_1_table_extraction import replace_tables
from No_2_knowledge_extraction import extract_key_sentences

# Define paths
input_file = './data/government'
extracted_knowledge_conceptual_file = './output/extracted_knowledge_conceptual.json'
conceptual_prompt = './prompts/superclass_extraction.txt'
tables_json = './output/tables.json'

# load the prompts
with open(conceptual_prompt, "r") as file:
    prompt_ke_conceptual = file.read()


def main():

    # Step 0: Initialize the extracted knowledge containers
    extracted_conceptual = []
    
    # Step 1: Load the input files
    documents = load_markdown_files(input_file)
    for filename, text in documents.items():

        # Step 2: Replace all tables with formatted tables and save to json
        with open(tables_json, "w") as f:
            json.dump([], f, indent=4)
        text = replace_tables(filename=filename, text=text, output_json=tables_json)
        print(f'{filename}: Tables extracted and replaced. Saved to {tables_json}.\n')

        # Step 3: Chunk each document
        chunks = chunk_text(text)
        print(f'{filename}: total chunks created: {len(chunks)}.\n')
        
        # Step 4: Extract knowledge from each chunk
        for i, chunk in enumerate(chunks):
            results = extract_key_sentences(chunk=chunk, prompt_ke=prompt_ke_conceptual)

            # Error checking
            if results is not None:
                # Save the extracted knowledge
                extracted_conceptual.append({
                    'file': filename,
                    'chunk_number': i,
                    'extracted_sentences': results
                })
            # Error handling for failed extraction
            else:
                print(f"Error extracting knowledge from {filename} chunk {i}.")

        # Status message
        print(f"Knowledge extracted from {filename} completed.\n")

    # Step 5: Save the extracted knowledge
    with open(extracted_knowledge_conceptual_file, "w") as f:
        json.dump(extracted_conceptual, f, indent=4)
    print(f"Knowledge conceptual extraction results saved to {extracted_knowledge_conceptual_file}.\n")
    
    
if __name__ == "__main__":
    main()