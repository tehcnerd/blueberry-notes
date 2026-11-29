import cv2
import indra_ocr

conv = indra_ocr.load(threads=4)

def extract(path_in, o):
    gray = cv2.cvtColor(cv2.imread(path_in), cv2.COLOR_BGR2GRAY)
    page = conv.ocr(gray)  
    with open(o,'a') as r:
        r.write(page.markdown)
        r.write('\n\n')
