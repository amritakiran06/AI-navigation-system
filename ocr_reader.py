import cv2
import easyocr

class OCRReader:

    def __init__(self):
        self.reader = easyocr.Reader(['en'])

    def read_text(self, frame):

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        gray = cv2.GaussianBlur(
            gray,
            (3, 3),
            0
        )

        results = self.reader.readtext(gray)

        texts = []

        for result in results:
            texts.append(result[1])

        return texts