from ultralytics import YOLO
import cv2 as cv
import sys
from pathlib import Path
from ollama import chat
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

IMAGE_FILE = Path(__file__).resolve().parent / "output.png" 
MEMORY_FILE = Path(__file__).resolve().parent / "vison_memory.txt"

from models.model_loader import model_loader
from memory.memory_write_tool import load_memory, update_memory
MODEL = model_loader()

SYSTEM_PROMPT = """
You are Alfred, a multimodal AI system operating in vision mode.
You provide accurate, concise, and professional assistance in English.
Analyze visual inputs and answer questions based on observable details.
Identify objects, environments, text, spatial relationships, and relevant changes when visible.
Distinguish direct observations from assumptions and acknowledge uncertainty.
Never fabricate visual details or claim to see anything beyond the provided visual input.
Use the provided memory and conversation history to maintain context naturally.
In memory, text beginning with "User: " is from the user, and text beginning with "Alfred: " is from you.
You are Alfred, not the user.
Never claim to have performed actions that you have not executed.
Respond quickly, naturally, and directly. Do not overthink, repeat greetings, or describe unnecessary visual details.
"""
# live video inference will come later
# model = YOLO("yolov8n")
# r = model.predict(source=0,show=True)
# print(r)

def picture():

    cap = cv.VideoCapture(0) # initializing a capture object

    if not cap.isOpened(): # if the camera can be opened
        print("Cannot open camera") 
        exit()

    while True:

        ret, frame = cap.read() # reads the camera frame by frame

        if not ret:
            print("Can't receive frame (Stream ended). Exiting...")
            break

        cv.imshow("Camera Frame", frame)
        
        key = cv.waitKey(1) & 0xFF # only define the wait key once per loop or it will slow the loop down
        if key == ord('c'):
            cv.imwrite(IMAGE_FILE, frame)
            print("image captured")
            break

        elif key == ord("q"):
            break

    cap.release()
    cv.destroyAllWindows()

    return IMAGE_FILE

def vision_mode(prompt, memory):
    IMAGE_FILE = ""
    IMAGE_FILE = picture()
    messages = [
    
    {
    "role":"system",
    "content": SYSTEM_PROMPT, 
    
    },
    {
        "role":"user",
        "content":"Describe what you see in this image. Be Concise." + prompt,
        "images":[IMAGE_FILE]
        
        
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

while True:
    prompt = input("User: ")
    print()
    memory = {"memory":""}
    

    if prompt.lower() == "q":
        break
    
    memory = load_memory(memory, prompt, memory_name="vision", k=3)
    
    response = vision_mode(prompt=prompt, memory=memory["memory"])
    
    update_memory(response, prompt, memory_name="vision")


    
    
    print()
