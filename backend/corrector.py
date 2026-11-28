from llama_cpp import Llama

llm = Llama(
    model_path="/data/self/02-projects/blueberry/backend/models/qwen2.5-3b-instruct-q4_k_m.gguf",  # use the -it (instruct) file
    n_ctx=8192,
    n_threads=8,
    verbose=True,
)

SYSTEM = """
You are an OCR error-correction engine.

Your task is to correct recognition errors in the supplied text.

RULES:
1. Correct spelling and obvious OCR character errors.
2. Preserve the original meaning and wording.
3. Preserve headings, paragraphs, lists and formatting.
4. Preserve mathematical expressions, symbols and variables.
5. Do not summarize, paraphrase or rewrite.
6. Do not complete unfinished sentences.
7. Do not invent missing information.
8. If a word is ambiguous, leave it unchanged.
9. Return only the corrected text.


TEXT:
"""

def correct(text: str) -> str:
    messages =[{"role": "user", "content": f"Text: {SYSTEM + text}"}]
    out = llm.create_chat_completion(
        messages=messages,
        temperature=0,
    )
    return out["choices"][0]["message"]["content"]

with open("1.md",'r') as r:
    text = r.readlines()
    r.close()
    print(text)

for line in text:     
    if line == '\n': 
       continue
    corrected_line = correct(line)
    
    with open("2.md","a") as w: 
        w.write(corrected_line + '\n')
        w.close()
     
# corrected_text = correct(formatted_text)


