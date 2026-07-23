from ultralytics import YOLO

# Load your trained model
model = YOLO("runs/detect/train/weights/best.pt")

# Start webcam (0 = default camera)
model.predict(
    source=0,
    show=True,
    conf=0.25
)