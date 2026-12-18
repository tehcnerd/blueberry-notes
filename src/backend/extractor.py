import cv2
import indra_ocr

def initiate_ocr():
    conv = indra_ocr.load(threads=4)
    return conv

def extract(path_in, o, conv):
    gray = cv2.cvtColor(cv2.imread(path_in), cv2.COLOR_BGR2GRAY)
    page = conv.ocr(gray)
    if os.path.exists(path_out):
            num = Path(path_out).stem[-1]
            if num.isdigit == False: 
                path_out = path_out + "1"
            elif num.isdigit == True:
                num += 1 
                path_out = path_out + "num"
                  
    with open(o,'a', encoding='utf-8') as r:
        r.write(page.markdown)
        r.write('\n')
        r.close()