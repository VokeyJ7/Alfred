models = ["", "", ""]

def model_loader():
    selection = input("select model: \n a) qwen3.5:2b (Light) \n b) qwen3.5:4b (Medium) \n c) qwen3.5:8b (High) \n > ")
    MODEL = ""
    MODEL = {
        "a": "qwen3.5:2b",
        "b": "qwen3.5:4b",
        "c": "qwen3.5:9b", 
        
    }.get(selection.lower(), MODEL)

    if selection.lower() not in ['a', 'b', 'c']:
        raise ValueError(f"{selection.lower()} is in an invalid selection for language models.\n" 
                         f"Available language model options: \n a) qwen3.5:2b b) qwen3.5:4b c) qwen3.5:9b")

    return MODEL
    


