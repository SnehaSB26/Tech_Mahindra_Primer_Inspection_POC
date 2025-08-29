# import numpy as np
# import cv2


# def crop_and_straighten_box(image, box_points, enforce_width_longer=True):
#     """
#     image:             Input image (NumPy array)
#     box_points:        List/array of shape (4, 2) of the bounding box corners (x,y).
#     enforce_width_longer: If True, the output image will have width >= height.

#     Returns:
#         warped: the cropped and straightened image patch
#     """
#     # 1. Ensure the points are in the correct initial order
#     rect = box_points           #order_points(box_points)
#     (tl, tr, br, bl) = rect

#     # 2. Compute the widths and heights of the bounding box
#     widthA = np.linalg.norm(br - bl)  # distance between bottom-right and bottom-left
#     widthB = np.linalg.norm(tr - tl)  # distance between top-right and top-left
#     maxWidth = int(max(widthA, widthB))

#     heightA = np.linalg.norm(tr - br)  # distance between top-right and bottom-right
#     heightB = np.linalg.norm(tl - bl)  # distance between top-left and bottom-left
#     maxHeight = int(max(heightA, heightB))

#     if enforce_width_longer and maxWidth < maxHeight:
#         rect = np.array([bl, tl, tr, br], dtype="float32")

#         # Recompute the new maxWidth, maxHeight after reordering
#         (tl, tr, br, bl) = rect

#         widthA  = np.linalg.norm(br - bl)
#         widthB  = np.linalg.norm(tr - tl)
#         maxWidth  = int(max(widthA, widthB))

#         heightA = np.linalg.norm(tr - br)
#         heightB = np.linalg.norm(tl - bl)
#         maxHeight = int(max(heightA, heightB))

#     # 3. Destination points for the warp
#     dst = np.array([
#         [0, 0],
#         [maxWidth - 1, 0],
#         [maxWidth - 1, maxHeight - 1],
#         [0, maxHeight - 1]
#     ], dtype="float32")

#     # 4. Perform the perspective transform
#     M = cv2.getPerspectiveTransform(rect, dst)
#     warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))

#     return warped





import numpy as np
import cv2


def order_points(pts):
    """
    Orders points in the following order:
    Top-left, top-right, bottom-right, bottom-left.
    """
    rect = np.zeros((4, 2), dtype="float32")

    # Sum and difference of points
    s = pts.sum(axis=1)
    diff = np.diff(pts, axis=1)

    # Top-left will have the smallest sum
    rect[0] = pts[np.argmin(s)]
    # Bottom-right will have the largest sum
    rect[2] = pts[np.argmax(s)]
    # Top-right will have the smallest difference
    rect[1] = pts[np.argmin(diff)]
    # Bottom-left will have the largest difference
    rect[3] = pts[np.argmax(diff)]

    return rect


def crop_and_straighten_box(image, box_points, enforce_width_longer=True):
    """
    image:             Input image (NumPy array)
    box_points:        List/array of shape (4, 2) of the bounding box corners (x,y).
    enforce_width_longer: If True, the output image will have width >= height.

    Returns:
        warped: the cropped and straightened image patch
    """
    # 1. Ensure the points are in the correct initial order
    rect = order_points(box_points)
    (tl, tr, br, bl) = rect

    # 2. Compute the widths and heights of the bounding box
    widthA = np.linalg.norm(br - bl)  # distance between bottom-right and bottom-left
    widthB = np.linalg.norm(tr - tl)  # distance between top-right and top-left
    maxWidth = int(max(widthA, widthB))

    heightA = np.linalg.norm(tr - br)  # distance between top-right and bottom-right
    heightB = np.linalg.norm(tl - bl)  # distance between top-left and bottom-left
    maxHeight = int(max(heightA, heightB))

    if enforce_width_longer and maxWidth < maxHeight:
        rect = np.array([bl, tl, tr, br], dtype="float32")

        # Recompute the new maxWidth, maxHeight after reordering
        (tl, tr, br, bl) = rect

        widthA = np.linalg.norm(br - bl)
        widthB = np.linalg.norm(tr - tl)
        maxWidth = int(max(widthA, widthB))

        heightA = np.linalg.norm(tr - br)
        heightB = np.linalg.norm(tl - bl)
        maxHeight = int(max(heightA, heightB))

    # 3. Destination points for the warp
    dst = np.array([
        [0, 0],
        [maxWidth - 1, 0],
        [maxWidth - 1, maxHeight - 1],
        [0, maxHeight - 1]
    ], dtype="float32")

    # 4. Perform the perspective transform
    M = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))

    return warped
