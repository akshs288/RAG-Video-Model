import whisper
import json
import os

model = whisper.load_model("medium")

all_refine_audio = os.listdir(r"D:\All Coding files\RAG-Video-Model\Refined Audios")

l = []
for audio_refine in all_refine_audio:
    transcribe_obj = model.transcribe(
        f"D:\All Coding files\RAG-Video-Model\Refined Audios\{audio_refine}",
        task="translate",
    )         # This is translating the voice into json format

    l.append(transcribe_obj)

with open(r"D:\All Coding files\RAG-Video-Model\ouput.json","w") as g:
    json.dump(l,g)       # These all are the chunks of all Audios

with open(r"D:\All Coding files\RAG-Video-Model\ouput.json") as f:
    all_data_chunks = json.load(f)
    main_d = {}
    c = 0
    for i in all_data_chunks:
        chunk_l = []
        for j in i["segments"]:
            d = {}
            d["Start"] = j['start']
            d["End"] = j['end']
            d['text'] = j['text']
            chunk_l.append(d)
        main_d["Chunks"] = chunk_l
        main_d["Full Text"] = i['text']

all_json_chunk = os.listdir(r"D:\All Coding files\RAG-Video-Model\All_JSON_chunks")

for json_file in all_json_chunk:
    with open(json_file,"w") as f:
        json.dump(main_d,f)


