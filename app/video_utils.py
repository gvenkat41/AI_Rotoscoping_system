import cv2
import os


def extract_frames(video_path, output_folder):

    os.makedirs(output_folder, exist_ok=True)

    cap = cv2.VideoCapture(video_path)

    frame_count = 0
    saved_count = 0

    FRAME_SKIP = 5

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        # SAVE EVERY 5TH FRAME
        if frame_count % FRAME_SKIP == 0:

            frame_path = os.path.join(
                output_folder,
                f"frame_{saved_count}.png"
            )

            cv2.imwrite(frame_path, frame)

            saved_count += 1

        frame_count += 1

    cap.release()

    print(f"Original frames: {frame_count}")
    print(f"Saved frames: {saved_count}")


def rebuild_video(frames_folder, output_path):

    frames = sorted(os.listdir(frames_folder))

    first = cv2.imread(
        os.path.join(frames_folder, frames[0])
    )

    height, width, _ = first.shape

    writer = cv2.VideoWriter(
        output_path,
        cv2.VideoWriter_fourcc(*"mp4v"),
        30,
        (width, height)
    )

    for frame_name in frames:

        frame = cv2.imread(
            os.path.join(frames_folder, frame_name)
        )

        writer.write(frame)

    writer.release()