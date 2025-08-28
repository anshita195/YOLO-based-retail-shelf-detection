# Smart Retail Shelf Inventory & Analytics

An end-to-end computer vision system for retail shelf analysis using YOLOv5 and Streamlit.

## Project Structure
```
.
├── data/
│   ├── images/        # Original images
│   ├── labels/        # YOLO format annotations
│   └── processed/     # Preprocessed images
├── convert_to_yolo.py # JSON to YOLO converter
└── requirements.txt   # Project dependencies
```

## Setup Instructions

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Convert annotations to YOLO format:
```bash
python convert_to_yolo.py
```

3. (Next steps will be added as we progress)

## Features (To be implemented)
- Real-time shelf analysis using webcam
- Product detection and counting
- Empty slot detection
- Stock level analytics
- Interactive dashboard

## Requirements
- Python 3.8+
- Webcam (for real-time analysis)
- CPU or GPU for model training 