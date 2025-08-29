# import cv2
# import numpy as np
# from ultralytics import YOLO
# from obb_transform import crop_and_straighten_box

# # Load models
# obb_model = YOLO('/home/sneha/sealant/primer_var1_detection_v1.pt')   # OBB detector
# classifier_model = YOLO('sealnt_cls_v1.pt')   # Classifier model

# # Target detection class
# target_detection_class = "box"

# # Input and output paths
# input_video_path = '/home/sneha/sealant/sealant_testing_video.mp4'
# output_video_path = '/home/sneha/sealant/final_out_new1.mp4'

# # Video I/O setup
# cap = cv2.VideoCapture(input_video_path)
# fourcc = cv2.VideoWriter_fourcc(*'mp4v')
# fps = cap.get(cv2.CAP_PROP_FPS)
# width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

# frame_idx = 0

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     output_frame = frame.copy()

#     # Run OBB detection
#     results = obb_model.predict(source=frame_rgb, conf=0.2, verbose=False)
#     result = results[0]

#     if result.obb is not None and len(result.obb) > 0:
#         for i, obb in enumerate(result.obb):
#             xyxyxyxy = obb.xyxyxyxy.cpu().numpy()
#             cls_id = int(obb.cls.cpu().numpy())
#             class_name = result.names[cls_id]

#             if class_name != target_detection_class:
#                 continue

#             flattened_coords = xyxyxyxy.flatten()
#             x1, y1, x2, y2, x3, y3, x4, y4 = flattened_coords
#             box_points = np.array([[x1, y1], [x2, y2], [x3, y3], [x4, y4]], dtype="float32")

#             cropped_box = crop_and_straighten_box(frame_rgb, box_points)
#             if cropped_box.size > 0:
#                 # Classify the cropped box
#                 resized_crop = cv2.resize(cropped_box, (64, 64))
#                 classification_result = classifier_model.predict(resized_crop, verbose=False)[0]
#                 predicted_class_id = int(classification_result.probs.top1)
#                 predicted_class_name = classifier_model.names[predicted_class_id]

#                 # Set color based on classification result
#                 if predicted_class_name.lower() == 'ok':
#                     box_color = (0, 255, 0)  # Green
#                 else:
#                     box_color = (0, 0, 255)  # Red

#                 # Draw polygon (bounding box)
#                 pts = np.array([[x1, y1], [x2, y2], [x3, y3], [x4, y4]], np.int32)
#                 pts = pts.reshape((-1, 1, 2))
#                 cv2.polylines(output_frame, [pts], isClosed=True, color=box_color, thickness=2)

#                 # Label at center
#                 cx, cy = int(np.mean([x1, x2, x3, x4])), int(np.mean([y1, y2, y3, y4]))
#                 cv2.putText(output_frame, predicted_class_name, (cx, cy),
#                             cv2.FONT_HERSHEY_SIMPLEX, 0.6, box_color, 2)

#     # Write final frame
#     out.write(output_frame)
#     print(f"Processed frame {frame_idx}")
#     frame_idx += 1

# # Release everything
# cap.release()
# out.release()
# print(f"\n✅ Inference completed. Output saved to: {output_video_path}")


######hard coded "OK"

import cv2
import numpy as np
from ultralytics import YOLO
from obb_transform import crop_and_straighten_box

# Load models
obb_model = YOLO('/home/sneha/Primer/primer_mahindra_poc/models/primer_var2_detection_v1.pt')
classifier_model = YOLO('/home/sneha/Primer/primer_mahindra_poc/models/primer_var2_cls_v1.pt')

target_detection_class = "box"

input_video_path = 'recording_20250826_180120.mp4'
output_video_path = 'v3.mp4'

cap = cv2.VideoCapture(input_video_path)
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

frame_idx = 0
tracked_boxes = []  # List of dicts: each box is {polygon, ok_count, hardcoded_ok}

def compute_iou(boxA, boxB):
    # boxA, boxB: np.array([[x1, y1], [x2, y2], [x3, y3], [x4, y4]])
    rectA = cv2.boundingRect(np.int32(boxA))
    rectB = cv2.boundingRect(np.int32(boxB))

    xA = max(rectA[0], rectB[0])
    yA = max(rectA[1], rectB[1])
    xB = min(rectA[0] + rectA[2], rectB[0] + rectB[2])
    yB = min(rectA[1] + rectA[3], rectB[1] + rectB[3])

    interArea = max(0, xB - xA) * max(0, yB - yA)
    boxAArea = rectA[2] * rectA[3]
    boxBArea = rectB[2] * rectB[3]

    if boxAArea + boxBArea - interArea == 0:
        return 0.0

    iou = interArea / float(boxAArea + boxBArea - interArea)
    return iou

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    output_frame = frame.copy()

    results = obb_model.predict(source=frame_rgb, conf=0.2, verbose=False)
    result = results[0]

    if result.obb is not None and len(result.obb) > 0:
        current_boxes = []

        for obb in result.obb:
            xyxyxyxy = obb.xyxyxyxy.cpu().numpy()
            cls_id = int(obb.cls.cpu().numpy())
            class_name = result.names[cls_id]

            if class_name != target_detection_class:
                continue

            flattened_coords = xyxyxyxy.flatten()
            box_points = np.array([
                [flattened_coords[0], flattened_coords[1]],
                [flattened_coords[2], flattened_coords[3]],
                [flattened_coords[4], flattened_coords[5]],
                [flattened_coords[6], flattened_coords[7]]
            ], dtype="float32")

            # Try to match with existing tracked boxes using IoU
            matched_idx = -1
            for i, tracked in enumerate(tracked_boxes):
                iou = compute_iou(box_points, tracked['polygon'])
                if iou > 0.5:
                    matched_idx = i
                    break

            if matched_idx >= 0:
                tracked = tracked_boxes[matched_idx]
            else:
                # Add new tracked box
                tracked = {'polygon': box_points, 'ok_count': 0, 'hardcoded_ok': False}
                tracked_boxes.append(tracked)

            # If hardcoded, skip classification
            if tracked['hardcoded_ok']:
                predicted_class_name = "ok"
            else:
                cropped_box = crop_and_straighten_box(frame_rgb, box_points)
                if cropped_box.size == 0:
                    continue
                resized_crop = cv2.resize(cropped_box, (64, 64))
                classification_result = classifier_model.predict(resized_crop, verbose=False)[0]
                predicted_class_id = int(classification_result.probs.top1)
                predicted_class_name = classifier_model.names[predicted_class_id]

                # Update counter
                if predicted_class_name.lower() == "ok":
                    tracked['ok_count'] += 1
                else:
                    tracked['ok_count'] = 0

                # Hardcode if condition met
                if tracked['ok_count'] >= 40: ####most imp parameter
                    tracked['hardcoded_ok'] = True
                    predicted_class_name = "ok"

                # Update tracked polygon (in case of small drift)
                tracked['polygon'] = box_points

            # Draw the box
            color = (0, 255, 0) if predicted_class_name.lower() == "ok" else (0, 0, 255)
            pts = np.int32(box_points).reshape((-1, 1, 2))
            cv2.polylines(output_frame, [pts], isClosed=True, color=color, thickness=2)

            cx, cy = np.mean(box_points, axis=0).astype(int)
            cv2.putText(output_frame, predicted_class_name, (cx, cy),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    out.write(output_frame)
    print(f"Processed frame {frame_idx}")
    frame_idx += 1

cap.release()
out.release()
print(f"\n✅ Inference completed. Output saved to: {output_video_path}")
