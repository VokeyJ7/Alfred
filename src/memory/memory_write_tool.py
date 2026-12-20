from pathlib import Path



# MEMORY_FILE = Path(__file__).resolve().parent / "memory.txt" # helps resolve file not found issue

# • __file__: A built-in Python variable that automatically holds the exact location of whichever script that line of code is written inside.
# • Path(...): A tool from Python's pathlib library that turns plain text into a smart folder/file address that works on Windows, Mac, and Linux.
# • .resolve(): Cleans up the address into a full, exact path starting from your hard drive (e.g., C:\Users\okeye\Downloads\Alfred\src\models\language_model.py).
# • .parent: Steps up one folder. Using .parent twice (.parent.parent) steps up two folders.

import os 

def load_memory(memory, message, memory_name):
    MEMORY_FILE = Path(__file__).resolve().parent / f"{memory_name}.txt"
    message = "User: " + message
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            memory["memory"] = "This is memory from the last conversation: \n" + message + "\n" + f.read() 

    else:
        with open(MEMORY_FILE, "w", encoding='utf8') as f:
                    f.write("This is the beginning of the memory. All memory will be stored in this file.")
        
        with open(MEMORY_FILE, 'r', encoding='utf8') as f:
             memory["memory"] = "\n" + "This is the stored memory: " + "\n" + message + "\n" + f.read()

    
    return memory



def update_memory(response, message, memory_name):
    MEMORY_FILE = Path(__file__).resolve().parent / f"{memory_name}.txt"
    message = "User: " + message
    response = "\n" + "Alfred: " + response
    with open(MEMORY_FILE, "a", encoding='utf8') as f:
        f.write("\n" + message + "\n" + response + "\n")

