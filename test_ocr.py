import cv2
from ocr_reader import OCRReader

ocr = OCRReader()

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    texts = ocr.read_text(frame)

    print(texts)

    cv2.imshow("OCR", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()