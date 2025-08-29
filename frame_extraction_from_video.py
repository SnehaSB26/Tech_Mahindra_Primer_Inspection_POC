# import cv2
# import os

# def extract_frames_from_folder(videos_dir, output_base_dir, desired_fps=0.05):
#     # Create output base directory if it doesn't exist
#     os.makedirs(output_base_dir, exist_ok=True)

#     # Loop through all files in the videos directory
#     for filename in os.listdir(videos_dir):
#         if filename.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
#             video_path = os.path.join(videos_dir, filename)
#             video_name = os.path.splitext(filename)[0]
#             output_dir = os.path.join(output_base_dir, video_name)

#             extract_frames(video_path, output_dir, desired_fps, video_name)

# def extract_frames(video_path, output_dir, desired_fps=1, video_name=""):
#     os.makedirs(output_dir, exist_ok=True)

#     cap = cv2.VideoCapture(video_path)
#     if not cap.isOpened():
#         print(f"Error: Cannot open video file {video_path}")
#         return

#     original_fps = int(cap.get(cv2.CAP_PROP_FPS))
#     frame_interval = max(int(original_fps / desired_fps), 1)

#     frame_count = 0
#     saved_frame_count = 0

#     while True:
#         ret, frame = cap.read()
#         if not ret:
#             break

#         if frame_count % frame_interval == 0:
#             frame_filename = os.path.join(output_dir, f"{video_name}_frame_{saved_frame_count:04d}.jpg")
#             cv2.imwrite(frame_filename, frame)
#             saved_frame_count += 1

#         frame_count += 1

#     cap.release()
#     print(f"{video_name}: {saved_frame_count} frames saved in '{output_dir}'")

# # Example usage
# videos_dir = '2nd_phase'
# output_base_dir = '2nd_phase_frames'
# desired_fps = 3
# extract_frames_from_folder(videos_dir, output_base_dir, desired_fps)


import cv2
import os

def extract_frames(video_path, output_folder, fps=2):
    # Extract the video file name (without extension)
    video_name = os.path.splitext(os.path.basename(video_path))[0]

    # Create output directory if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    # Open the video file
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    video_fps = cap.get(cv2.CAP_PROP_FPS)  # Original FPS of the video
    frame_interval = int(video_fps / fps)  # Interval between frames to extract

    frame_count = 0
    saved_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % frame_interval == 0:
            frame_filename = os.path.join(output_folder, f"{video_name}_frame_{saved_count:05d}.jpg")
            cv2.imwrite(frame_filename, frame)
            print(f"Saved: {video_name}_frame_{saved_count:05d}.jpg")
            saved_count += 1

        frame_count += 1

    cap.release()
    print(f"\n✅ Extracted {saved_count} frames from '{video_name}' to '{output_folder}'")

# Example usage
video_path = 'sealant_testing_video.mp4'
output_folder = 'sealant_cropsq'
extract_frames(video_path, output_folder, fps=1)