import requests
import os
import json
from pathlib import Path
import pandas as pd

json_folder = Path(r"D:\All Coding files\RAG-Video-Model\All_JSON_chunks")
all_json_file = os.listdir(json_folder)

file_path = []
for i in all_json_file:
    path_file = json_folder / i
    file_path.append(path_file)

def create_embedd(text_chunk):
    req = requests.post("http://localhost:11434/api/embed",json={
        "model":"bge-m3",
        "input":text_chunk
    })
    final_embedding = req.json()["embeddings"]
    return final_embedding

main_embeddings = []
chunk_id = 0

for i in file_path:
    with open(i) as f:
        i = i.stem     # stem attribute returns filename without extension
        refined_file_name = i.split(".")[0].split(" ")[1]
        number_audio = i.split(" ")[0]
        all_data = json.load(f)  # Fetched as List of dictionary

        all_chunks = [i["text"] for i in all_data]
        
        all_embeddings = create_embedd(all_chunks)    # List of list for each chunk its embeddings

        for j,text in enumerate(all_data):
            text['Id'] = number_audio
            text["Embedding"] = all_embeddings[j]
            chunk_id += 1
            main_embeddings.append(text)

df = pd.DataFrame.from_records(main_embeddings)
print(df)

