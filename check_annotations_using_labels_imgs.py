
# """
# This script processes a dataset of images and their corresponding YOLO-format annotation files.
# It performs the following tasks:

# 1. Defines the paths for the dataset including images, labels, and output directories.
# 2. Creates an output directory if it does not already exist.
# 3. Collects all image files with extensions .jpg, .png, or .jpeg from the images directory.
# 4. For each image:
#    - Loads the image and retrieves its dimensions.
#    - Finds the corresponding label file containing bounding box annotations in YOLO format.
#    - Reads the label file line by line to extract class IDs and normalized bounding box coordinates.
#    - Converts the normalized bounding box coordinates to pixel coordinates based on the image size.
#    - Draws the bounding boxes and class IDs on the image.
# 5. Saves the annotated images to the output directory.
# 6. Prints a confirmation message once all images are processed and saved.
# """

# import cv2
# import os

# # Paths
# base_path = '/home/sneha/Primer/primer_mahindra_poc/datasets/primer_var1'  # ← change this
# images_dir = os.path.join(base_path, 'images')
# labels_dir = os.path.join(base_path, 'labels')
# output_dir = os.path.join(base_path, 'output1')
# labels_txt_path = os.path.join(base_path, 'classes.txt')  # Class index to name mapping

# # Create output directory if it doesn't exist
# os.makedirs(output_dir, exist_ok=True)

# # Load class names from labels.txt
# with open(labels_txt_path, 'r') as f:
#     class_names = [line.strip() for line in f.readlines()]

# # Get list of image files
# image_files = [f for f in os.listdir(images_dir) if f.endswith(('.jpg', '.png', '.jpeg'))]

# for image_file in image_files:
#     # Load image
#     image_path = os.path.join(images_dir, image_file)
#     image = cv2.imread(image_path)
#     height, width = image.shape[:2]

#     # Corresponding label file
#     label_file = image_file.rsplit('.', 1)[0] + '.txt'
#     label_path = os.path.join(labels_dir, label_file)

#     # Draw bounding boxes
#     if os.path.exists(label_path):
#         with open(label_path, 'r') as f:
#             for line in f:
#                 parts = line.strip().split()
#                 if len(parts) == 5:
#                     class_id, x_center, y_center, w, h = map(float, parts)
#                     class_id = int(class_id)
#                     class_name = class_names[class_id] if class_id < len(class_names) else f"ID_{class_id}"
#                     # Convert from normalized to pixel values
#                     x1 = int((x_center - w / 2) * width)
#                     y1 = int((y_center - h / 2) * height)
#                     x2 = int((x_center + w / 2) * width)
#                     y2 = int((y_center + h / 2) * height)
#                     # Draw rectangle and label
#                     cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
#                     cv2.putText(image, class_name, (x1, y1 - 5),
#                                 cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

#     # Save the image with annotations
#     output_path = os.path.join(output_dir, image_file)
#     cv2.imwrite(output_path, image)

# print("✅ Annotated images saved in:", output_dir)

import cv2
import os
import math

# Paths
base_path = '/home/sneha/Primer/primer_mahindra_poc/datasets/primer_var1'
images_dir = os.path.join(base_path, 'images')
labels_dir = os.path.join(base_path, 'labels')
output_dir = os.path.join(base_path, 'output_obb')
labels_txt_path = os.path.join(base_path, 'classes.txt')

os.makedirs(output_dir, exist_ok=True)

# Load class names
with open(labels_txt_path, 'r') as f:
    class_names = [line.strip() for line in f.readlines()]

# Images
image_files = [f for f in os.listdir(images_dir) if f.endswith(('.jpg', '.png', '.jpeg'))]

for image_file in image_files:
    image_path = os.path.join(images_dir, image_file)
    image = cv2.imread(image_path)
    h, w = image.shape[:2]

    # Matching label file
    label_file = image_file.rsplit('.', 1)[0] + '.txt'
    label_path = os.path.join(labels_dir, label_file)

    if os.path.exists(label_path):
        with open(label_path, 'r') as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) == 6:  # class_id cx cy w h angle
                    class_id, cx, cy, bw, bh, angle = map(float, parts)
                    class_id = int(class_id)
                    class_name = class_names[class_id] if class_id < len(class_names) else f"ID_{class_id}"

                    # Convert normalized to pixels
                    cx, cy, bw, bh = cx * w, cy * h, bw * w, bh * h
                    angle_deg = math.degrees(angle)  # convert rad→deg if needed

                    # OpenCV rotated rectangle
                    rect = ((cx, cy), (bw, bh), angle_deg)
                    box = cv2.boxPoints(rect).astype(int)

                    # Draw polygon
                    cv2.polylines(image, [box], isClosed=True, color=(0, 255, 0), thickness=2)
                    cv2.putText(image, class_name, (box[0][0], box[0][1] - 5),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imwrite(os.path.join(output_dir, image_file), image)

print("✅ Annotated OBB images saved in:", output_dir)
