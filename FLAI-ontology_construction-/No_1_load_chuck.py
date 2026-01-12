import os
import glob
from tiktoken import encoding_for_model
import json

# Load markdown files
def load_markdown_files(folder_path):
    documents = {}
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)
        with open(file_path, 'r', encoding='utf-8') as f:
            documents[file_path] = f.read()
    return documents

# Chunk documents
def chunk_text(text, max_tokens=4096, model='gpt-4o'):
    tokenizer = encoding_for_model(model)
    tokens = tokenizer.encode(text)
    chunks = []
    start = 0
    while start < len(tokens):
        end = min(start + max_tokens, len(tokens))
        chunk = tokenizer.decode(tokens[start:end])
        chunks.append(chunk)
        start = end
    return chunks