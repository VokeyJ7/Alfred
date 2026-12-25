from pathlib import Path
from sentence_transformers import SentenceTransformer
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

# MEMORY_FILE = Path(__file__).resolve().parent / "memory.txt" # helps resolve file not found issue

# • __file__: A built-in Python variable that automatically holds the exact location of whichever script that line of code is written inside.
# • Path(...): A tool from Python's pathlib library that turns plain text into a smart folder/file address that works on Windows, Mac, and Linux.
# • .resolve(): Cleans up the address into a full, exact path starting from your hard drive (e.g., C:\Users\okeye\Downloads\Alfred\src\models\language_model.py).
# • .parent: Steps up one folder. Using .parent twice (.parent.parent) steps up two folders.
# doing this will help me access other folders in this project as modules for import
# but first make sure there is an __init__.py file in each folder (it's ok if it's empty)


import os 

def load_memory(memory, prompt, memory_name, k):
    """This approach adapted from the RAG search method.
    A function that applies learned embeddings on the prompt and memory. 
    Cosine similarity is performed on both prompt and memory embeddings. 
    Memory embeddings with the highest score are added to memory. Feeding 
    only relevant memory to Alfred can improve response time and make it less
    likely to hit input token limit. K is number of lines you want it to remember.

    """

    MEMORY_FILE = Path(__file__).resolve().parent / f"{memory_name}_memory.txt"
    prompt = "User: " + prompt
    if os.path.exists(MEMORY_FILE):

        with open(MEMORY_FILE, "r", encoding='utf8') as f:
            records = []
            scores = []
            q = np.array(model.encode(prompt), dtype=np.float32)
            q = q / np.linalg.norm(q) # normalizes to length 1
            for line in f:
                if line == "\n":
                    pass
                else:
                    v = np.array(model.encode(line), dtype=np.float32)
                    v = v / np.linalg.norm(v)
                    scores.append(q @ v) # @ means dot product aka cosine similarity
                    records.append(line)
        
        relevance_lst = np.argsort(scores)[::-1]
        relevance_idx_lst = relevance_lst[:k]
        output = ""
        for i in relevance_idx_lst:
            output += records[i].replace("\n", " ")

        memory['memory'] = output

    else:
        with open(MEMORY_FILE, "w", encoding='utf8') as f:
                    f.write("This is the beginning of the memory. All memory will be stored in this file.")
        
    
    return memory



def update_memory(response, prompt, memory_name):
    MEMORY_FILE = Path(__file__).resolve().parent / f"{memory_name}_memory.txt"
    prompt = "User: " + prompt
    response = "\n" + "Alfred: " + response
    with open(MEMORY_FILE, "a", encoding='utf8') as f:
        f.write("\n" + prompt + "\n" + response + "\n")

