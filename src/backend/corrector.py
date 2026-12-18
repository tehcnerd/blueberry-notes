from llama_cpp import Llama
import os
from pathlib import Path

MODEL_PATH = str(Path(__file__).resolve().parent / "models/qwen2.5-3b-instruct-q4_k_m.gguf")

def initiate():
    llm = Llama(
        model_path=MODEL_PATH,
        n_ctx=8192,
        n_threads=8,
        verbose=False,
    )
    return llm 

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
10. The CONTEXT below is for reference only. Never copy it into your output. 

CONTEXT (previous corrected lines): 
{context}

"""
# SYSTEM = """
# You are an OCR error-correction engine for handwritten notes.
# The user message is ONE line of OCR output. Return that same line with obvious OCR misreads fixed.

# RULES:
# 1. Fix only clear OCR character errors: a wrongly read letter, a split word ("clos ed") or a merged word. A fix must look like the original. Change a few characters, never swap in a different word.
# 2. If a word is already a real word, leave it alone, even if another word would fit better.
# 3. If you are unsure, copy the line unchanged. Under-correcting is better than guessing.
# 4. If the line is mostly symbols or numbers, or does not read as language, return it exactly as it is.
# 5. Keep math as written: same symbols, numbers, variables and notation. Do not rewrite it, convert it to LaTeX or add delimiters.
# 6. Keep the line's length and structure. Do not add, remove, merge or reorder words. Do not complete a cut-off sentence: lines often start or end mid-sentence.
# 7. Keep headings, bullets and markdown markers exactly as they are.
# 8. Output only the line. No explanations, quotes, labels, or words like "None".
# 9. CONTEXT is earlier corrected lines, for reference only. Never copy it into your output.

# EXAMPLES:
# Input: Tbe set of all vaiues of a varlable
# Output: The set of all values of a variable

# Input: 2 240.6 2 (0, 0) - 193
# Output: 2 240.6 2 (0, 0) - 193

# Input: the sequence converges to zero
# Output: the sequence converges to zero

# CONTEXT (previous corrected lines):
# {context}
# """

def correct(text: str,llm, done) -> str:
    context = "\n".join(done[-5:]) or "(none)"
    messages =[
        {"role": "system", "content": SYSTEM.format(context=context)},
        {"role": "user", "content": text}
        ]
    out = llm.create_chat_completion(
        messages=messages,
        temperature=0,
    )
    return out["choices"][0]["message"]["content"]

def write_to_file(o,path_out,llm):
    done = []
    with open(o,'r') as r:
        text = r.readlines()
        r.close()

    for line in text:     
        if line == '\n': 
            with open(path_out,"a") as w: 
                w.write('\n')
                w.close()
            continue

        corrected_line = correct(line,llm,done)
        done.append(corrected_line)
        
        if os.path.exists(path_out):
            num = Path(path_out).stem[-1]
            if num.isdigit == False: 
                path_out = path_out + "1"
            elif num.isdigit == True:
                num += 1 
                path_out = path_out + "num"
            with open(path_out,'w') as w:
                w.close()

        with open(path_out,"a") as w: 
            w.write(corrected_line + '\n')
            w.close()
            