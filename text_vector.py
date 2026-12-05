import requests
import os
import json
import numpy as np
from pathlib import Path
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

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
    return (final_embedding)

# create_embedd([" we have seen in our very first video that we can embed videos in html"," today i will tell you how to auto play the video"])

main_embeddings = []
chunk_id = 1

for i in file_path:
    with open(i) as f:
        i = i.stem     # stem attribute returns filename without extension
        file_name = i.split("/")[-1]
        all_data = json.load(f)
        all_embeddings = create_embedd([chunk_["text"] for chunk_ in all_data["Chunks"]])
        
        for i,chunk in enumerate(all_data["Chunks"]):
            chunk['title'] = file_name
            chunk['number'] = chunk_id
            chunk['Embeddings'] = all_embeddings[i]
            main_embeddings.append(chunk)

    chunk_id += 1

# print(main_embeddings)

df = pd.DataFrame.from_records(main_embeddings)

input_question = input("Enter Question for that you want to see video: ")
question_embedd = create_embedd([input_question])[0]   # These are the embeddings of question that user input

similarity = cosine_similarity(np.vstack(df["Embeddings"]),[question_embedd])


