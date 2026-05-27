# project title
AI Rotoscoping is a project that automatically separates a person or object from a video background using AI

# problem statement
Rotoscoping in VFX is usually done manually and takes a lot of time and effort.
This project uses AI to automatically detect and separate the foreground from the background in videos.
The goal is to make video editing faster and more efficient.


## Tech Stack

- Python — Core programming language
- FastAPI— Backend API for video upload and processing
- OpenCV — Frame extraction, image processing, and video reconstruction
- YOLOv8 Segmentation — Object segmentation model
- Ultralytics — YOLO model loading and inference
- PyTorch — Deep learning backend
- NumPy — Frame and array operations
- python-dotenv — Environment variable management
- Uvicorn — ASGI server for running FastAPI
- Docker — Containerized deployment
- VS Code — Development environment


# Features
- Video upload
- YOLOv8 segmentation
- Frame extraction
- Video reconstruction
- FastAPI backend
- Docker support


## How It Works

1. User uploads a video through the FastAPI API.
2. OpenCV extracts video frames.
3. YOLOv8 segmentation model processes each frame.
4. Segmented masks and overlays are generated.
5. Temporal smoothing improves frame consistency.
6. Processed frames are saved.
7. OpenCV rebuilds frames into the final segmented video.
8. Output video is stored in the outputs folder.


# project structure
AI_Rotoscoping/
│
├── app/
│   ├── main.py
│   ├── segmentation.py
│   ├── temporal_smoothing.py
│   ├── video_utils.py
│   ├── config.py
│   ├── logger.py
│   ├── requirements.txt
│   │
│   ├── uploads/
│   └── outputs/
│       ├── final_video.mp4
│       └── success_segmented/
│
├── weights/
│   └── yolov8n-seg.pt
│
├── venv/
│
├── .env
├── Dockerfile
├── .gitignore
└── README.md

# Important Note

For best compatibility, the generated output video is recommended to be played using VLC Media Player, as some default video players may not properly support OpenCV-generated codecs.