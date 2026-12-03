# AI Webcam Object Detector

A real-time object detection system built using **YOLOv8, Python, and OpenCV**.

## Project Overview

This project uses a webcam to detect objects in real time using artificial intelligence.

It combines:
- **YOLOv8:** Detects common objects such as bottles and mobile phones.
- **Custom-trained YOLOv8 model:** Detects bananas and banana peels.
- **OpenCV:** Captures webcam video and displays detection results.

## Features

- Real-time webcam object detection
- Detection of common everyday objects
- Custom banana and banana peel detection
- Bounding boxes and object labels
- Custom model training using a self-prepared dataset

## Technologies Used

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- Roboflow
- Visual Studio Code

## Project Structure

```text
AI-Webcam-Object-Detector/
├── main.py
├── train.py
├── capture_images.py
├── requirements.txt
├── README.md
├── yolov8n.pt
├── models/
│   └── best.pt
└── banana_dataset/
    ├── train/
    ├── valid/
    ├── test/
    └── data.yaml
```

## Installation

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python main.py
```

## Custom Model

The custom model was trained to recognize:
- Banana
- Banana peel

The general YOLOv8 model is used alongside the custom model to detect common objects.

## Future Improvements

- Add more custom object classes
- Improve detection accuracy
- Optimize webcam detection speed
- Develop a graphical user interface

## Author

B.Tech Electronics and Communication Engineering Student

