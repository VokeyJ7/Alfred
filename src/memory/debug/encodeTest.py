from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")


# adapted from RAG search method
memory = {'memory': ""}
prompt = "Hello my name is Veltman"
def smart_memory(memory, prompt, k):
    """ A function that applies learned embeddings on the prompt and memory. 
     Cosine similarity is performed on both prompt and memory embeddings. 
     Memory embeddings with the highest score are added to memory. Feeding 
     only relevant memory to Alfred can improve response time and make it less
     likely to hit input token limit.
       """
    with open("exampleText.txt", "r") as f:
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
                scores.append(q @ v)
                records.append(line)
    k = 3
    relevance_lst = np.argsort(scores)[::-1]
    relevance_idx_lst = relevance_lst[:k]
    output = ""
    for i in relevance_idx_lst:
        output += records[i].replace("\n", " ")

    memory['memory'] = output
    
    return memory



memory = smart_memory(memory=memory, prompt=prompt, k=3)

print(memory)
