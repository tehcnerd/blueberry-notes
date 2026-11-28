import cv2
import indra_ocr

path = "/data/self/02-projects/blueberry/backend/data/"
conv = indra_ocr.load(threads=4)

gray = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2GRAY)
page = conv.ocr(gray)                     # an image in memory


with open('1.md','w') as r:
    r.write(page.markdown)
