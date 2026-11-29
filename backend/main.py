from extractor import extract
from corrector import write_to_file, initiate
import os 
import shutil 

APP_PATH = '/data/self/02-projects/blueberry'
TMP_PATH = os.path.join(APP_PATH,'backend/tmp')
OUT_PATH = os.path.join(APP_PATH,'out')

def exists(path): 
    bool = os.path.exists(path)
    return bool
def run():
    if not exists(TMP_PATH): 
        os.mkdir(TMP_PATH)
    if not exists(f'{TMP_PATH}/img'): 
        os.mkdir(f'{TMP_PATH}/img')
    if not exists(f'{TMP_PATH}/pdf'): 
        os.mkdir(f'{TMP_PATH}/pdf')
    if not exists(OUT_PATH): 
        os.mkdir(OUT_PATH)
def to_temp(path): 
    if os.path.isdir(path):
        
        files = os.listdir(path)
        for file in files: 
            
            if os.path.isdir(os.path.join(path,file)): 
               dir_path = os.path.join(path,file)
               _files = os.listdir(dir_path)

               if not os.path.exists(f'{TMP_PATH}/{file}'): 
                    os.mkdir(f'{TMP_PATH}/{file}')

               for _file in _files:
                    if _file.endswith((".png",".jpeg",".jpg")): 
                        shutil.copy2(os.path.join(dir_path,_file),f'{TMP_PATH}/{file}')

            elif file.endswith((".png",".jpeg",".jpg")): 
                shutil.copy2(os.path.join(path,file), f'{TMP_PATH}/img')
        
            elif file.endswith('.pdf'):
                shutil.copy2(os.path.join(path,file), f'{TMP_PATH}/pdf')
def corrector(llm): 
    files = os.listdir(TMP_PATH)

    for file in files: 
        if file.endswith(".md"):
           file_path = os.path.join(TMP_PATH,file)
           if os.path.getsize(file_path) == 0:
              continue 
           print(f'correcting {file}')       
           write_to_file(file_path,os.path.join(OUT_PATH,file),llm)
    
    shutil.rmtree(TMP_PATH,ignore_errors=True)
    os.mkdir(TMP_PATH)
def transcribe(path): 
    to_temp(path)

    files = os.listdir(TMP_PATH) 

    for file in files: 
        if os.path.isdir(os.path.join(TMP_PATH,file)):
           tmp_out_path = f'{TMP_PATH}/{file}_out.md'
           if not os.path.exists(tmp_out_path): 
              with open(tmp_out_path,'w') as w:
                   w.close() 

           dir_path = os.path.join(TMP_PATH,file)
           _files = os.listdir(dir_path)
           
           for _file in _files: 
                extract(os.path.join(dir_path,_file),tmp_out_path)
                print(f'transcribed {_file}')

run()
transcribe('backend/tmp_data/')
llm = initiate()
corrector(llm)