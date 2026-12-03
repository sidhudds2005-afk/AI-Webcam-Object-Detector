
import cv2
from ultralytics import YOLO

print("Loading general object detection model...")
general_model = YOLO("yolov8n.pt")

print("Loading custom banana detection model...")
banana_model = YOLO("models/best.pt")

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Cannot access webcam")
    exit()

print("Combined AI Object Detection Started!")
print("Press Q to quit.")

while True:
    success, frame = camera.read()

    if not success:
        print("Cannot read webcam")
        break

    # Detect common objects
    general_results = general_model(frame, conf=0.40, verbose=False)

    # Draw common object detections
    detected_frame = general_results[0].plot()

    # Detect banana and banana peel
    banana_results = banana_model(frame, conf=0.50, verbose=False)

    # Draw custom detections on the same frame
    detected_frame = banana_results[0].plot(img=detected_frame)

    cv2.imshow("Combined AI Object Detector", detected_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

print("Detection stopped.")
