
# #This code is cropping the bounding box but not in angled
# import os
# from ultralytics import YOLO
# import cv2
# import numpy as np
# from obb_transform import crop_and_straighten_box


# # Load the trained weights
# model = YOLO('model_training/runs/obb/train3/weights/best.pt')

# # Input and output directories
# input_folder = '/home/sneha/sealant/images'
# output_folder = '/home/sneha/sealant/images_output1'
# inferenced_images_folder = os.path.join(output_folder, 'inferenced_images')
# cropped_boxes_folder = os.path.join(output_folder, 'cropped_boxes')

# # Create output directories if they don't exist
# os.makedirs(inferenced_images_folder, exist_ok=True)
# os.makedirs(cropped_boxes_folder, exist_ok=True)

# # Iterate over all images in the input folder
# for file_name in os.listdir(input_folder):
#     file_path = os.path.join(input_folder, file_name)
    
#     # Check if the file is an image
#     if file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
#         print(f"Processing image: {file_name}")
#         # Load the image
#         im = cv2.imread(file_path)
#         im_rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)  # Convert to RGB for YOLO
        
#         # Run predictions with a lower confidence threshold
#         results = model.predict(source=im_rgb, conf=0.2)  # Lower confidence threshold

#         # Print raw results for debugging
#         print(f"Raw results for {file_name}: {results}")
#         print(f"Detected class names: {results[0].names}")  # Print class names

#         # Save the inference image
#         inference_image_path = os.path.join(inferenced_images_folder, file_name)
#         result_image = results[0].plot()
#         cv2.imwrite(inference_image_path, cv2.cvtColor(result_image, cv2.COLOR_RGB2BGR))

#         # Extract OBB coordinates
#         if results[0].obb is not None and len(results[0].obb) > 0:
#             print(f"OBB Detections found in {file_name}: {len(results[0].obb)}")
#             for i, obb in enumerate(results[0].obb):
#                 # Extract the OBB coordinates from `xyxyxyxy`
#                 xyxyxyxy = obb.xyxyxyxy.cpu().numpy()  # Convert to NumPy array
                
#                 # Flatten the array to get all 8 coordinates
#                 flattened_coords = xyxyxyxy.flatten()  # Shape becomes (8,)
                
#                 # Unpack the 8 coordinates
#                 x1, y1, x2, y2, x3, y3, x4, y4 = flattened_coords
#                 print(f"OBB {i} coordinates: x1={x1}, y1={y1}, x2={x2}, y2={y2}, x3={x3}, y3={y3}, x4={x4}, y4={y4}")
                
#                 # Crop and save the image if valid
#                 box_points = np.array([[x1, y1], [x2, y2], [x3, y3], [x4, y4]], dtype="float32")
#                 cropped_box = crop_and_straighten_box(im_rgb, box_points)
#                 if cropped_box.size > 0:
#                     cropped_image_name = f"{os.path.splitext(file_name)[0]}_obb_{i}.png"
#                     cropped_image_path = os.path.join(cropped_boxes_folder, cropped_image_name)
#                     cv2.imwrite(cropped_image_path, cropped_box)
#                     print(f"Saved cropped OBB {i} for {file_name}")
#                 else:
#                     print(f"Empty cropped image for OBB {i} in {file_name}")
#         else:
#             print(f"No OBB detections in {file_name}")



# import os
# from ultralytics import YOLO
# import cv2
# import numpy as np
# from obb_transform import crop_and_straighten_box

# # Load the trained weights
# model = YOLO('/home/sneha/sealant/sealant_detection_v1.pt')

# # Input and output directories
# input_folder = '/home/sneha/sealant/model_training/sealant_split/train/images'
# output_folder = 'output2'
# inferenced_images_folder = os.path.join(output_folder, 'inferenced_images')
# cropped_boxes_folder = os.path.join(output_folder, 'cropped_boxes')

# # Create output directories if they don't exist
# os.makedirs(inferenced_images_folder, exist_ok=True)
# os.makedirs(cropped_boxes_folder, exist_ok=True)

# # Iterate over all images in the input folder
# for file_name in os.listdir(input_folder):
#     file_path = os.path.join(input_folder, file_name)
    
#     if file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
#         print(f"Processing image: {file_name}")
#         im = cv2.imread(file_path)
#         im_rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)

#         # Run OBB detection
#         results = model.predict(source=im_rgb, conf=0.2)
#         result = results[0]

#         # Save inference image
#         inference_image_path = os.path.join(inferenced_images_folder, file_name)
#         result_image = result.plot()
#         cv2.imwrite(inference_image_path, cv2.cvtColor(result_image, cv2.COLOR_RGB2BGR))

#         # Check for OBB detections
#         if result.obb is not None and len(result.obb) > 0:
#             print(f"OBB Detections found in {file_name}: {len(result.obb)}")

#             for i, obb in enumerate(result.obb):
#                 xyxyxyxy = obb.xyxyxyxy.cpu().numpy()
#                 cls_id = int(obb.cls.cpu().numpy())
#                 class_name = result.names[cls_id]

#                 # Get coordinates
#                 flattened_coords = xyxyxyxy.flatten()
#                 x1, y1, x2, y2, x3, y3, x4, y4 = flattened_coords
#                 box_points = np.array([[x1, y1], [x2, y2], [x3, y3], [x4, y4]], dtype="float32")

#                 # Crop and straighten
#                 cropped_box = crop_and_straighten_box(im_rgb, box_points)
#                 if cropped_box.size > 0:
#                     # Create class-specific folder
#                     class_folder = os.path.join(cropped_boxes_folder, class_name)
#                     os.makedirs(class_folder, exist_ok=True)

#                     # Save cropped image
#                     cropped_image_name = f"{os.path.splitext(file_name)[0]}_{class_name}_obb_{i}.png"
#                     cropped_image_path = os.path.join(class_folder, cropped_image_name)
#                     cv2.imwrite(cropped_image_path, cropped_box)
#                     print(f"Saved {class_name} crop: {cropped_image_name}")
#                 else:
#                     print(f"Empty cropped image for {class_name} OBB {i} in {file_name}")
#         else:
#             print(f"No OBB detections in {file_name}")



# import os
# from ultralytics import YOLO
# import cv2
# import numpy as np
# from obb_transform import crop_and_straighten_box

# # Load models
# obb_model = YOLO('/home/sneha/sealant/sealant_detection_v1.pt')  # OBB detector
# classifier_model = YOLO('/home/sneha/sealant/sealnt_cls_v1.pt')   # YOLO classification model

# # Set the detection class name to run classifier on
# target_detection_class = "box"  # apply classifier only on this detection class

# # Directories
# input_folder = '/home/sneha/sealant/model_training/sealant_split/train/images'
# output_folder = '/home/sneha/sealant/sop'
# inferenced_images_folder = os.path.join(output_folder, 'inferenced_images')
# cropped_boxes_folder = os.path.join(output_folder, 'cropped_boxes')
# classified_output_folder = os.path.join(output_folder, 'classified_outputs')

# # Create output directories
# os.makedirs(inferenced_images_folder, exist_ok=True)
# os.makedirs(cropped_boxes_folder, exist_ok=True)
# os.makedirs(classified_output_folder, exist_ok=True)

# # Iterate over all images
# for file_name in os.listdir(input_folder):
#     file_path = os.path.join(input_folder, file_name)
    
#     if file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
#         print(f"\nProcessing image: {file_name}")
#         im = cv2.imread(file_path)
#         im_rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)

#         # Run OBB detection
#         results = obb_model.predict(source=im_rgb, conf=0.2)
#         result = results[0]

#         # Save inference image
#         inference_image_path = os.path.join(inferenced_images_folder, file_name)
#         result_image = result.plot()
#         cv2.imwrite(inference_image_path, cv2.cvtColor(result_image, cv2.COLOR_RGB2BGR))

#         if result.obb is not None and len(result.obb) > 0:
#             print(f"OBB Detections found in {file_name}: {len(result.obb)}")

#             for i, obb in enumerate(result.obb):
#                 xyxyxyxy = obb.xyxyxyxy.cpu().numpy()
#                 cls_id = int(obb.cls.cpu().numpy())
#                 class_name = result.names[cls_id]

#                 # Get coordinates
#                 flattened_coords = xyxyxyxy.flatten()
#                 x1, y1, x2, y2, x3, y3, x4, y4 = flattened_coords
#                 box_points = np.array([[x1, y1], [x2, y2], [x3, y3], [x4, y4]], dtype="float32")

#                 # Crop and straighten
#                 cropped_box = crop_and_straighten_box(im_rgb, box_points)
#                 if cropped_box.size > 0:
#                     # Save cropped box to class-specific folder
#                     class_folder = os.path.join(cropped_boxes_folder, class_name)
#                     os.makedirs(class_folder, exist_ok=True)
#                     cropped_image_name = f"{os.path.splitext(file_name)[0]}_{class_name}_obb_{i}.png"
#                     cropped_image_path = os.path.join(class_folder, cropped_image_name)
#                     cv2.imwrite(cropped_image_path, cropped_box)
#                     print(f"Saved {class_name} crop: {cropped_image_name}")

#                     # Apply classifier if class matches target
#                     if class_name == target_detection_class:
#                         # Resize crop to 224x224 if required by classifier
#                         resized_crop = cv2.resize(cropped_box, (224, 224))  # Classifier expects 224x224
#                         classification_result = classifier_model.predict(resized_crop, verbose=False)[0]
#                         predicted_class_id = int(classification_result.probs.top1)
#                         predicted_class_name = classifier_model.names[predicted_class_id]
#                         print(f" → Classified as: {predicted_class_name}")

#                         # Save in classified_outputs/{predicted_class}/
#                         class_output_dir = os.path.join(classified_output_folder, predicted_class_name)
#                         os.makedirs(class_output_dir, exist_ok=True)
#                         classified_crop_path = os.path.join(class_output_dir, cropped_image_name)
#                         cv2.imwrite(classified_crop_path, cropped_box)

#                 else:
#                     print(f"Empty cropped image for {class_name} OBB {i} in {file_name}")
#         else:
#             print(f"No OBB detections in {file_name}")


import os
import cv2
import numpy as np
from ultralytics import YOLO
from obb_transform import crop_and_straighten_box

# Load models
obb_model = YOLO('/home/sneha/sealant/sealant_detection_v1.pt')  # OBB detector
classifier_model = YOLO('/home/sneha/sealant/sealnt_cls_v1.pt')  # YOLO classifier

# Target detection class
target_detection_class = "box"

# Paths
input_video_path = '/home/sneha/sealant/sealant_testing_video.mp4'
output_folder = '/home/sneha/sealant/sop_video_output'
os.makedirs(output_folder, exist_ok=True)

cropped_boxes_folder = os.path.join(output_folder, 'cropped_boxes')
classified_output_folder = os.path.join(output_folder, 'classified_outputs')
os.makedirs(cropped_boxes_folder, exist_ok=True)
os.makedirs(classified_output_folder, exist_ok=True)

# Video I/O setup
cap = cv2.VideoCapture(input_video_path)
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
fps = cap.get(cv2.CAP_PROP_FPS)
width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
output_video_path = os.path.join(output_folder, 'output_with_detections.mp4')
out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

frame_idx = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Run OBB detection
    results = obb_model.predict(source=frame_rgb, conf=0.2, verbose=False)
    result = results[0]
    annotated_frame = result.plot()

    if result.obb is not None and len(result.obb) > 0:
        for i, obb in enumerate(result.obb):
            xyxyxyxy = obb.xyxyxyxy.cpu().numpy()
            cls_id = int(obb.cls.cpu().numpy())
            class_name = result.names[cls_id]

            flattened_coords = xyxyxyxy.flatten()
            x1, y1, x2, y2, x3, y3, x4, y4 = flattened_coords
            box_points = np.array([[x1, y1], [x2, y2], [x3, y3], [x4, y4]], dtype="float32")

            cropped_box = crop_and_straighten_box(frame_rgb, box_points)
            if cropped_box.size > 0:
                # Save cropped image
                class_folder = os.path.join(cropped_boxes_folder, class_name)
                os.makedirs(class_folder, exist_ok=True)
                cropped_image_name = f"frame{frame_idx}_{class_name}_obb_{i}.png"
                cropped_image_path = os.path.join(class_folder, cropped_image_name)
                cv2.imwrite(cropped_image_path, cropped_box)

                # Classify only for target class
                if class_name == target_detection_class:
                    resized_crop = cv2.resize(cropped_box, (224, 224))
                    classification_result = classifier_model.predict(resized_crop, verbose=False)[0]
                    predicted_class_id = int(classification_result.probs.top1)
                    predicted_class_name = classifier_model.names[predicted_class_id]

                    # Save classification result
                    class_output_dir = os.path.join(classified_output_folder, predicted_class_name)
                    os.makedirs(class_output_dir, exist_ok=True)
                    classified_crop_path = os.path.join(class_output_dir, cropped_image_name)
                    cv2.imwrite(classified_crop_path, cropped_box)

                    # Annotate classified result on the frame
                    cx, cy = int(np.mean([x1, x2, x3, x4])), int(np.mean([y1, y2, y3, y4]))
                    cv2.putText(annotated_frame, predicted_class_name, (cx, cy),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    # Write annotated frame to video
    out.write(cv2.cvtColor(annotated_frame, cv2.COLOR_RGB2BGR))
    print(f"Processed frame {frame_idx}")
    frame_idx += 1

# Cleanup
cap.release()
out.release()
print(f"\n✅ Inference completed. Output saved to: {output_video_path}")
