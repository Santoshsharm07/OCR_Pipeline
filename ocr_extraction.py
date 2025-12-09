
import easyocr
import cv2

def extract_text_from_image(image_path):
    """
    Extracts text from an image using EasyOCR.
    """
    reader = easyocr.Reader(['en'])
    result = reader.readtext(image_path)

    extracted_text = []
    for (bbox, text, prob) in result:
        extracted_text.append(text)

    return " ".join(extracted_text)

def extract_text_from_preprocessed_image(image_array):
    """
    Extracts text from a preprocessed image (numpy array) using EasyOCR.
    """
    reader = easyocr.Reader(['en'])
    result = reader.readtext(image_array)

    extracted_text = []
    for (bbox, text, prob) in result:
        extracted_text.append(text)

    return " ".join(extracted_text)
