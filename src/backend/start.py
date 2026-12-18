from src.backend.extractor import extract, initiate_ocr
from src.backend.corrector import write_to_file, initiate
import os 
import shutil
import time 
import pymupdf
from pathlib import Path 
import secrets
import string 

GREEN = "\x1b[32m"
YELLOW = "\x1b[33m"
RED = "\x1b[31m"
RESET = "\x1b[0m"

alphabets = string.ascii_uppercase + string.digits # for .cache random folder names
transcribed = []
corrected = []

APP_PATH = Path(__file__).parent.parent.parent
TMP_PATH = APP_PATH / "src/backend/tmp"
OUT_PATH = APP_PATH / "out"
DATA = APP_PATH / "src/backend/data"

def initialize():
    """Initialize and create missing folders."""
    os.makedirs(TMP_PATH,exist_ok=True)
    os.makedirs(TMP_PATH / "img",exist_ok=True)
    os.makedirs(TMP_PATH / "pdf", exist_ok=True)
    os.makedirs(APP_PATH / "out", exist_ok=True)
    os.makedirs(DATA , exist_ok=True)
    os.makedirs(TMP_PATH.parent / ".cache", exist_ok=True)
       
def to_temp(path): 
    """Move the files and folders in data/ for structured transcription and pipeline."""
    print(f'\n{GREEN}INFO{RESET}:       Preparing files...')
    if os.path.isdir(path):
        
        dirs = os.listdir(path)
        for df in dirs: 
            if os.path.isdir(path / df): 
               dir_path = path / df
               _files = os.listdir(dir_path)

               os.makedirs(TMP_PATH / df, exist_ok=True) 

               for _file in _files:
                    if _file.endswith((".png",".jpeg",".jpg")): 
                        shutil.copy2(dir_path / _file, TMP_PATH / df)
                    
                    elif _file.endswith(".pdf"):
                        pdf_path = dir_path / _file
                        os.makedirs(TMP_PATH / df / _file.strip('.'), exist_ok=True)
                        print(f'{GREEN}INFO{RESET}:     Extracting {pdf_path}')
                        doc = pymupdf.open(pdf_path)
                        for page_num in range(len(doc)):
                            page = doc.load_page(page_num)
                            pix = page.get_pixmap(dpi=300)
                            pix.save(f'{TMP_PATH}/{df}/{_file.strip('.')}/{_file.strip('.')}_{page_num + 1}.png')
                                

            elif df.endswith((".png",".jpeg",".jpg")): 
                shutil.copy2(path / df, TMP_PATH / "img/")
        
            elif df.endswith('.pdf'):
                pdf_path = os.path.join(path,df)
                os.makedirs(f'{TMP_PATH}/{df.strip('.')}',exist_ok=True)
                
                doc = pymupdf.open(pdf_path)
                for page_num in range(len(doc)):
                    page = doc.load_page(page_num)
                    pix = page.get_pixmap(dpi=300)
                    pix.save(f'{TMP_PATH}/{df}/{df.strip('.pdf')}_{page_num + 1}.png')

def unique_path(directory, name):
    """Return directory/name, or directory/<stem>-1<ext>, -2, ... if that name is taken,
    so a repeat run never collides with or overwrites earlier output."""
    directory = Path(directory)
    candidate = directory / name
    stem, suffix = candidate.stem, candidate.suffix
    n = 1
    while candidate.exists():
        candidate = directory / f"{stem}-{n}{suffix}"
        n += 1
    return candidate

def corrector(do): 
    """Correction++"""
    toc = TMP_PATH / "toc"
    if do == True:
        llm = initiate()
        for file in os.listdir(toc):
            if not file.endswith(".md"):
                continue
            file_path = toc / file
            if os.path.getsize(file_path) == 0:
                continue
            print(f'{GREEN}INFO{RESET}:     correcting {file}')
            write_to_file(file_path, unique_path(OUT_PATH, file), llm)
            corrected.append(file)
    else:
        for file in os.listdir(toc):
            if file.endswith(".md"):
                shutil.move(toc / file, unique_path(OUT_PATH, file))
        print(f'{GREEN}INFO{RESET}:     Skipping Correction...')
    
def quit():
    """Quit and cache the /data folder"""
    rand = "".join(secrets.choice(alphabets) for _ in range(20))
    shutil.rmtree(TMP_PATH,ignore_errors=True)
    shutil.copytree(DATA,TMP_PATH.parent / ".cache" / str(rand))
    shutil.rmtree(DATA, ignore_errors=True)
    os.makedirs(DATA , exist_ok=True)

def transcribe(path): 
    """Transcribe the png files saved in tmp/ and save it to tmp/toc/"""
    dirs = os.listdir(TMP_PATH) 
    conv = initiate_ocr()
    for sdir in dirs: 
        dir_path = TMP_PATH / sdir
        if os.path.isdir(dir_path):
            if len(os.listdir(dir_path))>0:
                tmp_out_path =  TMP_PATH / f'toc/{sdir}_out.md'
                tmp_out_path.parent.mkdir(parents=True, exist_ok=True) 
                tmp_out_path.touch()

            files = os.listdir(dir_path)
            files.sort(key=lambda f: os.path.getmtime(dir_path / f))
            print(f'{GREEN}INFO{RESET}:     files in {dir_path}: {files}')
            for file in files: 
                extract(dir_path / file,tmp_out_path, conv)
                transcribed.append(file)
                print(f'{GREEN}INFO{RESET}:     transcribed {file}')

def start(to_correct): 
    """Start the transcription, watches the data/ directory for changes, and fires on change."""
    try:
        initialize()
        print(f"{GREEN}INFO{RESET}:     {YELLOW}uploads{RESET}: {DATA}")
        print(f"{GREEN}INFO{RESET}:     {YELLOW}saved{RESET}: {OUT_PATH}")
        print(f"{GREEN}INFO{RESET}:     Waiting for files...")
        while len(os.listdir(DATA))<=0:
            time.sleep(0.5)
            pass
        to_temp(DATA)
        transcribe(DATA)
        print(f"{GREEN}INFO{RESET}:     Transcribed:", transcribed)
        corrector(to_correct)
        print(f'{GREEN}INFO{RESET}:     Corrected:', corrected)
        quit()

    except KeyboardInterrupt:
        print("{GREEN}INFO{RESET}:     Quitting...")