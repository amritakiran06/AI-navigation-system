import cv2
from detector import ObjectDetector

detector = ObjectDetector()

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    results = detector.detect(frame)

    annotated_frame = results[0].plot()

    cv2.imshow("Detection", annotated_frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()