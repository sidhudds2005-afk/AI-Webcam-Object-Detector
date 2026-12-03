
from ultralytics import YOLO

print("Loading YOLO model...")

# Load the pretrained YOLOv8 nano model
model = YOLO("yolov8n.pt")

print("Starting custom training...")

# Train using our banana dataset
model.train(
    data="banana_dataset/data.yaml",
    epochs=30,
    imgsz=416,
    batch=4,
    device="cpu",
    workers=0,
    project="runs",
    name="banana_detector"
)

print("Training completed!")
