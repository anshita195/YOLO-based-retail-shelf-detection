from ultralytics import YOLO
import os
import argparse

def train_model():
    # Initialize YOLOv5 model
    model = YOLO('yolov5m.pt')  # Load the medium YOLOv5 model
    
    # Print dataset information
    print("Dataset configuration:")
    print(f"Training images: {len(os.listdir('data/train/images'))}")
    print(f"Validation images: {len(os.listdir('data/val/images'))}")
    print(f"Training labels: {len(os.listdir('data/train/labels'))}")
    print(f"Validation labels: {len(os.listdir('data/val/labels'))}")
    
    # Train the model
    results = model.train(
        data='data/data.yaml',
        epochs=100,
        imgsz=640,
        batch=16,
        patience=args.patience,  # Use the patience argument
        save=True,
        device='cpu'  # Use CPU for training
    )
    
    print("Training completed!")
    print("Model saved in runs/detect/train/weights/")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train YOLOv5 model")
    parser.add_argument('--epochs', type=int, default=1)  # number of epochs
    parser.add_argument('--patience', type=int, default=5)  # early stopping patience
    args = parser.parse_args()
    train_model() 