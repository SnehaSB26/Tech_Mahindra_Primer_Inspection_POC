
"""
This script splits an image dataset along with corresponding label files into training, testing, and validation sets.

Steps:
1. Define source directories for images and labels.
2. Create output directories for train, test, and valid splits, each having separate 'images' and 'labels' folders.
3. List and shuffle all image files.
4. Calculate the number of images for each split (80% train, 10% test, 10% validation).
5. Split the image files into three lists accordingly.
6. Copy the image files and their corresponding label files (with the same base name but '.txt' extension) to their respective directories.
7. Print the number of files copied to each split.

This helps organize your dataset into the common structure expected for training YOLO or similar models.
"""

import os
import shutil
import random

# Define paths
images_dir = '/home/sneha/IP_cluster_gurgoan/model_training_v3/model_building/final_bezel_data/images'
labels_dir = '/home/sneha/IP_cluster_gurgoan/model_training_v3/model_building/final_bezel_data/labels'
output_dir = '/home/sneha/IP_cluster_gurgoan/model_training_v3/model_building/final_bezel_dataset_split'

# Create train, test, and valid directories dynamically
train_dir = os.path.join(output_dir, 'train')
test_dir = os.path.join(output_dir, 'test')
valid_dir = os.path.join(output_dir, 'valid')

for split_dir in [train_dir, test_dir, valid_dir]:
    os.makedirs(os.path.join(split_dir, 'images'), exist_ok=True)
    os.makedirs(os.path.join(split_dir, 'labels'), exist_ok=True)

# List all image files
image_files = [f for f in os.listdir(images_dir) if os.path.isfile(os.path.join(images_dir, f))]

# Shuffle images
random.shuffle(image_files)

# Calculate number of images for each split
total_images = len(image_files)
train_count = int(0.80 * total_images)
test_count = int(0.1 * total_images)
valid_count = total_images - train_count - test_count

# Ensure valid_count is non-negative
if valid_count < 0:
    raise ValueError("Not enough images to split into the required sizes.")

# Split the data
train_files = image_files[:train_count]
test_files = image_files[train_count:train_count + test_count]
valid_files = image_files[train_count + test_count:]

def copy_files(file_list, dest_images, dest_labels):
    for file_name in file_list:
        image_path = os.path.join(images_dir, file_name)
        label_path = os.path.join(labels_dir, file_name.replace('.jpg', '.txt'))  # Adjust extension if necessary
        if os.path.isfile(label_path):
            shutil.copy(image_path, dest_images)
            shutil.copy(label_path, dest_labels)

# Copy files to respective directories
copy_files(train_files, os.path.join(train_dir, 'images'), os.path.join(train_dir, 'labels'))
copy_files(test_files, os.path.join(test_dir, 'images'), os.path.join(test_dir, 'labels'))
copy_files(valid_files, os.path.join(valid_dir, 'images'), os.path.join(valid_dir, 'labels'))

print(f"Train: {len(train_files)} files")
print(f"Test: {len(test_files)} files")
print(f"Valid: {len(valid_files)} files")
