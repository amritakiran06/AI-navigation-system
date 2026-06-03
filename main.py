import cv2
import time
import re

from detector import ObjectDetector
from ocr_reader import OCRReader
from voice import VoiceAssistant
from navigation import NavigationEngine


def clean_ocr_text(texts):
    """
    Converts:
    T E C H N O L O G Y -> TECHNOLOGY

    Removes unnecessary spacing.
    """

    cleaned = []

    for text in texts:

        text = re.sub(r'\s+', ' ', text).strip()

        words = text.split()

        # Join letters if OCR detected one character at a time
        if len(words) > 2 and all(len(word) == 1 for word in words):
            text = ''.join(words)

        cleaned.append(text)

    return ' '.join(cleaned)


# Initialize modules
detector = ObjectDetector()
ocr = OCRReader()
voice = VoiceAssistant()
nav = NavigationEngine()


cap = cv2.VideoCapture(0)

cap.set(3, 640)
cap.set(4, 480)

voice.speak("Smart navigation system started")

last_object_time = 0
last_ocr_time = 0

last_spoken_objects = ""
last_spoken_text = ""

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = detector.detect(frame)

    # Draw boxes
    annotated_frame = results[0].plot()

    current_time = time.time()

    if current_time - last_object_time > 5:

        frame_width = frame.shape[1]

        guidance = nav.analyze_scene(
            results,
            frame_width
        )

        if guidance:

            message = ". ".join(guidance)

            if message != last_spoken_objects:

                voice.speak(message)

                last_spoken_objects = message

        last_object_time = current_time

    if current_time - last_ocr_time > 10:

        texts = ocr.read_text(frame)

        if texts:

            clean_text = clean_ocr_text(texts)

            # Ignore very short OCR detections
            if len(clean_text) > 3:

                if clean_text != last_spoken_text:

                    voice.speak(
                        f"Detected text: {clean_text}"
                    )

                    last_spoken_text = clean_text

        last_ocr_time = current_time

    cv2.imshow(
        "Smart Navigation",
        annotated_frame
    )

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()