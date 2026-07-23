from ultralytics import YOLO

# Load your trained model
model = YOLO("runs/detect/train/weights/best.pt")

# Predict on all images
model.predict(
    source="images",
    save=True,
    show=False,
    conf=0.25
)

print("Prediction completed!")