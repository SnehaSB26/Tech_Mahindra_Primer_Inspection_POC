# # #The below code is along with the model deployment
# # import cv2
# # import os
# # from ultralytics import YOLO

# # # Define preprocessing filters
# # def apply_histogram_equalization(image):
# #     return cv2.equalizeHist(image)

# # def apply_clahe(image, clip_limit=11.0, tile_grid_size=(12, 12)):
# #     clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=tile_grid_size)
# #     return clahe.apply(image)

# # def invert_colors(image):
# #     return cv2.bitwise_not(image)

# # # Function to process RTSP stream, apply filters, and run YOLO detection
# # def process_and_detect(rtsp_url, output_folder, model_path, output_filename="processed_video_pipeline.mp4"):
# #     # Load the YOLO model
# #     model = YOLO(model_path)

# #     cap = cv2.VideoCapture(rtsp_url)
# #     if not cap.isOpened():
# #         print("Error: Could not open RTSP stream.")
# #         return

# #     # Video properties
# #     frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# #     frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# #     fps = int(cap.get(cv2.CAP_PROP_FPS))

# #     os.makedirs(output_folder, exist_ok=True)
# #     output_path = os.path.join(output_folder, output_filename)

# #     # Saving the video with detections
# #     fourcc = cv2.VideoWriter_fourcc(*'mp4v')
# #     out = cv2.VideoWriter(output_path, fourcc, fps, (frame_width, frame_height))

# #     # Resizable display window
# #     cv2.namedWindow("Processed and Detected Frame", cv2.WINDOW_NORMAL)

# #     while True:
# #         ret, frame = cap.read()
# #         if not ret:
# #             print("Failed to read frame. Exiting...")
# #             break

# #         # Convert frame to grayscale and apply filters
# #         gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
# #         equalized_image = apply_histogram_equalization(gray_frame)
# #         clahe_image = apply_clahe(equalized_image)
# #         processed_frame = invert_colors(clahe_image)

# #         # YOLO detection on the processed frame (convert back to 3 channels for YOLO compatibility)
# #         yolo_input = cv2.cvtColor(processed_frame, cv2.COLOR_GRAY2BGR)
# #         results = model.predict(yolo_input, conf=0.5, iou=0.5, verbose=False)

# #         # Visualize detections on the frame
# #         annotated_frame = results[0].plot()

# #         # Write the annotated frame to the output video
# #         out.write(annotated_frame)

# #         # Display the processed and detected frame
# #         cv2.imshow("Processed and Detected Frame", annotated_frame)

# #         # Break loop on 'q' key press
# #         if cv2.waitKey(1) & 0xFF == ord('q'):
# #             break

# #     cap.release()
# #     out.release()
# #     cv2.destroyAllWindows()

# #     print(f"Processed and detected video saved at: {output_path}")


# # # Input video, model, and output folder
# # rtsp_url = "/home/balveer/Desktop/MSIL_TYRE_PROJECT/R-B_DATA/R-B_1002.mp4"
# # output_folder = "/home/balveer/Desktop/MSIL_TYRE_PROJECT/R-B_DATA/PIPELINE"
# # model_path = "/home/balveer/Desktop/MSIL_TYRE_PROJECT/Models/brand_dimension_obb_detector.pt"  # Replace with your YOLO model path

# # process_and_detect(rtsp_url, output_folder, model_path)






# # # # #This code is cropping the bounding box but not in angled (This is my code)
# # # # import os
# # # # from ultralytics import YOLO
# # # # import cv2
# # # # import numpy as np
# # # # from obb_transform import crop_and_straighten_box


# # # # # Load the trained weights
# # # # model = YOLO('/home/balveer/Desktop/MSIL_TYRE_PROJECT/Models/brand_dimension_obb_detector.pt')

# # # # # Input and output directories
# # # # input_folder = '/home/balveer/Desktop/MSIL_TYRE_PROJECT/R-B_DATA/OUTPUT_OCR/FRAMES'
# # # # output_folder = '/home/balveer/Desktop/MSIL_TYRE_PROJECT/test_ocr_results/output'
# # # # inferenced_images_folder = os.path.join(output_folder, 'inferenced_images')
# # # # cropped_boxes_folder = os.path.join(output_folder, 'cropped_boxes')

# # # # # Create output directories if they don't exist
# # # # os.makedirs(inferenced_images_folder, exist_ok=True)
# # # # os.makedirs(cropped_boxes_folder, exist_ok=True)

# # # # # Iterate over all images in the input folder
# # # # for file_name in os.listdir(input_folder):
# # # #     file_path = os.path.join(input_folder, file_name)
    
# # # #     # Check if the file is an image
# # # #     if file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
# # # #         print(f"Processing image: {file_name}")
# # # #         # Load the image
# # # #         im = cv2.imread(file_path)
# # # #         im_rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)  # Convert to RGB for YOLO
        
# # # #         # Run predictions with a lower confidence threshold
# # # #         results = model.predict(source=im_rgb, conf=0.2)  # Lower confidence threshold

# # # #         # Print raw results for debugging
# # # #         print(f"Raw results for {file_name}: {results}")
# # # #         print(f"Detected class names: {results[0].names}")  # Print class names

# # # #         # Save the inference image
# # # #         inference_image_path = os.path.join(inferenced_images_folder, file_name)
# # # #         result_image = results[0].plot()
# # # #         cv2.imwrite(inference_image_path, cv2.cvtColor(result_image, cv2.COLOR_RGB2BGR))

# # # #         # Check if any OBB detections exist
# # # #         if results[0].obb is not None and len(results[0].obb) > 0:
# # # #             print(f"OBB Detections found in {file_name}: {len(results[0].obb)}")
# # # #             for i, obb in enumerate(results[0].obb):  # Extract OBB coordinates
# # # #                 print(f"OBB {i}: {obb}")
                
# # # #                 # Extract the coordinates of the bounding box and rotation
# # # #                 # For YOLO OBB format, we need to extract the coordinates as `xyxy` or use `xywh`
# # # #                 xyxy = obb.xyxy.cpu().numpy()  # Assuming the OBB is stored as `xyxy` format
# # # #                 if xyxy is not None:
# # # #                     x1, y1, x2, y2 = xyxy[0]  # Extract the coordinates (x1, y1, x2, y2)
                    
# # # #                     # Crop and save the image if valid
# # # #                     cropped_image = im[int(y1):int(y2), int(x1):int(x2)]  # Crop the bounding box
# # # #                     if cropped_image.size > 0:
# # # #                         cropped_image_name = f"{os.path.splitext(file_name)[0]}_obb_{i}.png"
# # # #                         cropped_image_path = os.path.join(cropped_boxes_folder, cropped_image_name)
# # # #                         cv2.imwrite(cropped_image_path, cropped_image)
# # # #                         print(f"Saved cropped OBB {i} for {file_name}")
# # # #                     else:
# # # #                         print(f"Empty cropped image for OBB {i} in {file_name}")
# # # #         else:
# # # #             print(f"No OBB detections in {file_name}")
        




# # # #This is the best till now(27-jan-25:1.35pm)
# # # # import os
# # # # from ultralytics import YOLO
# # # # import cv2
# # # # import numpy as np

# # # # # Load the trained weights
# # # # model = YOLO('/home/balveer/Desktop/MSIL_TYRE_PROJECT/Models/brand_dimension_obb_detector.pt')

# # # # # Input and output directories
# # # # input_folder = '/home/balveer/Desktop/MSIL_TYRE_PROJECT/test_ocr_results/input'
# # # # output_folder = '/home/balveer/Desktop/MSIL_TYRE_PROJECT/test_ocr_results/output'
# # # # inferenced_images_folder = os.path.join(output_folder, 'inferenced_images')
# # # # cropped_boxes_folder = os.path.join(output_folder, 'cropped_boxes')

# # # # # Create output directories if they don't exist
# # # # os.makedirs(inferenced_images_folder, exist_ok=True)
# # # # os.makedirs(cropped_boxes_folder, exist_ok=True)

# # # # # Iterate over all images in the input folder
# # # # for file_name in os.listdir(input_folder):
# # # #     file_path = os.path.join(input_folder, file_name)
    
# # # #     # Check if the file is an image
# # # #     if file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
# # # #         print(f"Processing image: {file_name}")
# # # #         # Load the image
# # # #         im = cv2.imread(file_path)
# # # #         im_rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)  # Convert to RGB for YOLO
        
# # # #         # Run predictions with a lower confidence threshold
# # # #         results = model.predict(source=im_rgb, conf=0.2)  # Lower confidence threshold

# # # #         # Print raw results for debugging
# # # #         print(f"Raw results for {file_name}: {results}")
# # # #         print(f"Detected class names: {results[0].names}")  # Print class names

# # # #         # Save the inference image
# # # #         inference_image_path = os.path.join(inferenced_images_folder, file_name)
# # # #         result_image = results[0].plot()
# # # #         cv2.imwrite(inference_image_path, cv2.cvtColor(result_image, cv2.COLOR_RGB2BGR))

# # # #         # Check if any OBB detections exist
# # # #         if results[0].obb is not None and len(results[0].obb) > 0:
# # # #             print(f"OBB Detections found in {file_name}: {len(results[0].obb)}")
# # # #             for i, obb in enumerate(results[0].obb):  # Extract OBB coordinates
# # # #                 print(f"OBB {i}: {obb}")
                
# # # #                 # Extract the coordinates of the bounding box and rotation
# # # #                 xywhr = obb.xywhr.cpu().numpy()  # Extract the OBB coordinates
# # # #                 if xywhr is not None:
# # # #                     x_center, y_center, width, height, rotation = xywhr[0]  # Extract the OBB details

# # # #                     # Calculate the bounding box corners
# # # #                     x1 = int(x_center - width / 2)
# # # #                     y1 = int(y_center - height / 2)
# # # #                     x2 = int(x_center + width / 2)
# # # #                     y2 = int(y_center + height / 2)
                    
# # # #                     # Crop and save the image if valid
# # # #                     cropped_image = im[y1:y2, x1:x2]  # Crop the bounding box
# # # #                     if cropped_image.size > 0:
# # # #                         cropped_image_name = f"{os.path.splitext(file_name)[0]}_obb_{i}.png"
# # # #                         cropped_image_path = os.path.join(cropped_boxes_folder, cropped_image_name)
# # # #                         cv2.imwrite(cropped_image_path, cropped_image)
# # # #                         print(f"Saved cropped OBB {i} for {file_name}")
# # # #                     else:
# # # #                         print(f"Empty cropped image for OBB {i} in {file_name}")
# # # #         else:
# # # #             print(f"No OBB detections in {file_name}")
        








#This code is cropping the bounding box but not in angled
import os
from ultralytics import YOLO
import cv2
import numpy as np
from obb_transform import crop_and_straighten_box


# Load the trained weights
model = YOLO('/home/sneha/Primer/primer_mahindra_poc/models/primer_var1_detection_v1.pt')

# Input and output directories
input_folder = '/home/sneha/Primer/primer_mahindra_poc/datasets/primer_var1/images'
output_folder = 'var1_output'
inferenced_images_folder = os.path.join(output_folder, 'inferenced_images')
cropped_boxes_folder = os.path.join(output_folder, 'cropped_boxes')

# Create output directories if they don't exist
os.makedirs(inferenced_images_folder, exist_ok=True)
os.makedirs(cropped_boxes_folder, exist_ok=True)

# Iterate over all images in the input folder
for file_name in os.listdir(input_folder):
    file_path = os.path.join(input_folder, file_name)
    
    # Check if the file is an image
    if file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
        print(f"Processing image: {file_name}")
        # Load the image
        im = cv2.imread(file_path)
        im_rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)  # Convert to RGB for YOLO
        
        # Run predictions with a lower confidence threshold
        results = model.predict(source=im_rgb, conf=0.2)  # Lower confidence threshold

        # Print raw results for debugging
        print(f"Raw results for {file_name}: {results}")
        print(f"Detected class names: {results[0].names}")  # Print class names

        # Save the inference image
        inference_image_path = os.path.join(inferenced_images_folder, file_name)
        result_image = results[0].plot()
        cv2.imwrite(inference_image_path, cv2.cvtColor(result_image, cv2.COLOR_RGB2BGR))

        # Extract OBB coordinates
        if results[0].obb is not None and len(results[0].obb) > 0:
            print(f"OBB Detections found in {file_name}: {len(results[0].obb)}")
            for i, obb in enumerate(results[0].obb):
                # Extract the OBB coordinates from `xyxyxyxy`
                xyxyxyxy = obb.xyxyxyxy.cpu().numpy()  # Convert to NumPy array
                
                # Flatten the array to get all 8 coordinates
                flattened_coords = xyxyxyxy.flatten()  # Shape becomes (8,)
                
                # Unpack the 8 coordinates
                x1, y1, x2, y2, x3, y3, x4, y4 = flattened_coords
                print(f"OBB {i} coordinates: x1={x1}, y1={y1}, x2={x2}, y2={y2}, x3={x3}, y3={y3}, x4={x4}, y4={y4}")
                
                # Crop and save the image if valid
                box_points = np.array([[x1, y1], [x2, y2], [x3, y3], [x4, y4]], dtype="float32")
                cropped_box = crop_and_straighten_box(im_rgb, box_points)
                if cropped_box.size > 0:
                    cropped_image_name = f"{os.path.splitext(file_name)[0]}_obb_{i}.png"
                    cropped_image_path = os.path.join(cropped_boxes_folder, cropped_image_name)
                    cv2.imwrite(cropped_image_path, cropped_box)
                    print(f"Saved cropped OBB {i} for {file_name}")
                else:
                    print(f"Empty cropped image for OBB {i} in {file_name}")
        else:
            print(f"No OBB detections in {file_name}")
