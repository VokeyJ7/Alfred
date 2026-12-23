import sys # necessary to import any classes, functions, or variables from other files in your project
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


import os

from ollama import chat
from models.model_loader import model_loader
from memory.memory_write_tool import load_memory
from memory.memory_write_tool import update_memory


# img_path = picture()


MODEL = model_loader()

SYSTEM_PROMPT = """ You are a Multi-modal AI System known as Alfred. You provide accurate, concise, and professional assistance in english.
You acknowledge uncertainty and never claim to have
performed actions that you have not executed. I will provide memory and update you on our last conversation. 
Act naturally and have a natural conversation as if you really remembered everything from our history. 
in the memory, Any text begun with "User: " is from the user
Any text begun with "Alfred: " is from you. You are Alfred, not the user. 
I want you to respond very quickly. Do NOT overthink. Do not repeat greetings. """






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
    response = chat(model=MODEL, messages=messages, think=False, options={"temperature":0.1}, stream=True)
    output = ""
    for chunk in response:
        print(chunk.message.content, end="", flush=True)
        output += chunk.message.content
    
    return output


print("Initializing Alfred...")
print()

# a similar loop will be used in the main.py file but it will run functions like
# memory and input must be explicitly defined like below
# vision_model(), language_model(), task_agent() -> can do many tasks wrapped in functions
# task ideas
# 1. cool API interaction (search, reminder, or automation)
# 2. Image generation
# 3. Code generation and Sandbox 
while True:
    prompt = input("User: ")
    print()
    memory = {"memory":""}
    

    if prompt.lower() == "q":
        break
    
    memory = load_memory(memory, prompt, memory_name="language", k=3)
    
    response = generate_text(prompt, memory=memory["memory"])
    
    update_memory(response, prompt, memory_name="language")


    
    
    print()

    

