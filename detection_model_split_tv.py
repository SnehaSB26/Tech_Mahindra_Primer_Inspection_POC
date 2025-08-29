import os
import shutil
import random

# Define paths
images_dir = '/home/eternal/sneha/sealant/primer_var2/images'
labels_dir = 'primer_var2/labels'
output_dir = 'primer_var2_split'

# Create only train and valid directories dynamically
train_dir = os.path.join(output_dir, 'train')
valid_dir = os.path.join(output_dir, 'valid')

for split_dir in [train_dir, valid_dir]:
    os.makedirs(os.path.join(split_dir, 'images'), exist_ok=True)
    os.makedirs(os.path.join(split_dir, 'labels'), exist_ok=True)

# List all image files
image_files = [f for f in os.listdir(images_dir) if os.path.isfile(os.path.join(images_dir, f))]

# Shuffle images
random.shuffle(image_files)

# Calculate number of images for each split
total_images = len(image_files)
train_count = int(0.80 * total_images)
valid_count = total_images - train_count

# Split the data
train_files = image_files[:train_count]
valid_files = image_files[train_count:]

def copy_files(file_list, dest_images, dest_labels):
    for file_name in file_list:
        image_path = os.path.join(images_dir, file_name)
        label_path = os.path.join(labels_dir, file_name.replace('.jpg', '.txt'))  # Adjust if using .png or others
        if os.path.isfile(label_path):
            shutil.copy(image_path, dest_images)
            shutil.copy(label_path, dest_labels)

# Copy files to respective directories
copy_files(train_files, os.path.join(train_dir, 'images'), os.path.join(train_dir, 'labels'))
copy_files(valid_files, os.path.join(valid_dir, 'images'), os.path.join(valid_dir, 'labels'))

print(f"Train: {len(train_files)} files")
print(f"Valid: {len(valid_files)} files")
