from ollama import chat
import os

MODEL = 'qwen3.5:0.8b'

SYSTEM_PROMPT = """ You are a Multi-modal AI System known as Alfred. You provide accurate, concise, and professional assistance in english.
You acknowledge uncertainty and never claim to have
performed actions that you have not executed. I will provide memory and update you on our last conversation."""







def generate_text(prompt, memory):
    
    messages = [
        
        {
        "role":"system",
        "content": SYSTEM_PROMPT, 
        
        },
        {
            "role":"user",
            "content":prompt,
            
        },

        {
            "role":"system",
            "content": memory
        }


    
    ]
    response = chat(model=MODEL, messages=messages, think=False)
    return response.message.content


print("Initializing Alfred...")


while True:
    message = input("User: ")
    memory = {"memory":""}
    
    if os.path.exists("src/models/memory.txt"):
        with open("src/models/memory.txt", "r") as f:
                memory["memory"] = "This is memory from the last conversation: \n" + message + "\n" + f.read() 
    
    if message.lower() == "q":
        break
    
    response = generate_text(message, memory=memory["memory"])
   

    with open("src/models/memory.txt", "a") as f:
        f.write(response + "\n")
    
    print("Alfred: ", response)

    

