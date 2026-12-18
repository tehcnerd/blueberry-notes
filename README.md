# blueberry-notes

Turn photos, scans and PDFs of notes into markdown, locally. Upload through a web page hosted locally. 

## Setup

Needs Python 3.12+.

```bash
git clone https://github.com/tehcnerd/blueberry-notes
cd blueberry-notes
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install fastapi uvicorn python-multipart pymupdf opencv-python indra-ocr llama-cpp-python
```

Only for `--correct` (optional LLM correction), download the model (~ 2.1 GB):

```bash
mkdir -p src/backend/models
curl -L -o src/backend/models/qwen2.5-3b-instruct-q4_k_m.gguf \
  https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/resolve/main/qwen2.5-3b-instruct-q4_k_m.gguf
```

## Run

```bash
python run.py                # OCR only
python run.py --correct      # OCR + LLM correction
python run.py --port 9000    # custom port (default 8000)
```

1. Open `http://localhost:8000` (or `http://<computer-ip>:8000` from your phone on the same Wi-Fi).
2. Pick files or a folder, then press **Upload** once.
3. Wait for the terminal to finish. Results are in out in `out/`


## On usage: 
- Accepted: `.png`, `.jpg`, `.jpeg`, `.pdf` (lowercase extensions).
- Put PDFs at the top level, not inside a folder.
