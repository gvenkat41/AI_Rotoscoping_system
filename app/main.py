from fastapi import FastAPI, File, UploadFile

import os
import shutil
import cv2

from segmentation import SegmentationEngine
from temporal_smoothing import TemporalSmoothing
from video_utils import extract_frames, rebuild_video
from logger import logger

app = FastAPI()

segmenter = SegmentationEngine()
smoother = TemporalSmoothing()

UPLOAD_DIR = "uploads"
OUTPUT_DIR = "outputs"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


@app.get("/")
def home():

    return {
        "message": "Welcome to the AI Rotoscoping API"
    }


@app.post("/segment_video/")
async def segment_video(file: UploadFile = File(...)):

    logger.info(f"Video uploaded: {file.filename}")

    # SAVE VIDEO
    video_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(video_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # EXTRACT VIDEO NAME
    video_name = os.path.splitext(file.filename)[0]

    # FOLDERS
    frames_folder = os.path.join(
        UPLOAD_DIR,
        f"{video_name}_frames"
    )

    segmented_folder = os.path.join(
        OUTPUT_DIR,
        f"{video_name}_segmented"
    )

    os.makedirs(frames_folder, exist_ok=True)
    os.makedirs(segmented_folder, exist_ok=True)

    # EXTRACT FRAMES
    extract_frames(video_path, frames_folder)

    frames = sorted(os.listdir(frames_folder))

    previous_output = None

    # PROCESS FRAMES
    for frame_name in frames:

        frame_path = os.path.join(
            frames_folder,
            frame_name
        )

        frame = cv2.imread(frame_path)

        segmented_frame = segmenter.segment_frame(frame)

        if previous_output is not None:

            segmented_frame = smoother.smooth(
                previous_output,
                segmented_frame
            )

        # SAVE SEGMENTED FRAME
        output_frame_path = os.path.join(
            segmented_folder,
            frame_name
        )

        cv2.imwrite(
            output_frame_path,
            segmented_frame
        )

        previous_output = segmented_frame.copy()

    # REBUILD VIDEO
    final_video = os.path.join(
        OUTPUT_DIR,
        "final_video.mp4"
    )

    rebuild_video(
        segmented_folder,
        final_video
    )

    logger.info(
        f"Video processing completed: {final_video}"
    )

    return {
        "message": "Video segmented successfully",
        "output_video": final_video
    }