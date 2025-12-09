
import cv2
import numpy as np

def deskew_image(image_path):
    """
    Deskews a slightly tilted image.
    """
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Image not found at {image_path}")

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.bitwise_not(gray)

    # Threshold the image
    thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]

    # Get coordinates of non-zero pixels
    coords = np.column_stack(np.where(thresh > 0))

    # Get the rotated bounding box
    angle = cv2.minAreaRect(coords)[-1]

    # Adjust the angle for landscape vs. portrait orientation
    if angle < -45:
        angle = -(90 + angle)
    else:
        angle = -angle

    # Rotate the image to deskew
    (h, w) = img.shape[:2]
    center = (w // 2, h // 2)
    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

    return rotated

def enhance_image(image, alpha=1.5, beta=0):
    """
    Enhances image quality (contrast and brightness).
    alpha: Contrast control (1.0-3.0)
    beta: Brightness control (0-100)
    """
    enhanced = cv2.convertScaleAbs(image, alpha=alpha, beta=beta)
    return enhanced


def preprocess_image(image_path):
    """
    Applies deskewing and enhancement to an image.
    """
    deskewed_img = deskew_image(image_path)
    enhanced_img = enhance_image(deskewed_img)
    return enhanced_img
