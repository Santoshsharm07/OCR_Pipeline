
from image_preprocessing import preprocess_image
from ocr_extraction import extract_text_from_preprocessed_image
from text_cleaning import clean_text
from pii_detection import detect_pii
import cv2
import json

def save_pipeline_output(output_data, output_filename="pipeline_output.json"):
    """
    Saves the pipeline output (extracted text and PII) to a JSON file.
    """
    with open(output_filename, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=4)
    print(f"Pipeline output saved to {output_filename}")

def run_pipeline(image_path):
    """
    Runs the end-to-end OCR and PII extraction pipeline.
    """
    # Step 1: Pre-processing
    preprocessed_image = preprocess_image(image_path)

    # Step 2: OCR
    extracted_text = extract_text_from_preprocessed_image(preprocessed_image)

    # Step 3: Text Cleaning
    cleaned_text = clean_text(extracted_text)

    # Step 4: PII Detection
    pii_data = detect_pii(cleaned_text)

    output = {
        "Text": cleaned_text,
        "PII": pii_data
    }

    return output

if __name__ == "__main__":
    # Example usage (replace with your image path)
    image_path = "page_30.jpg"  # You'll need to provide an example image
    try:
        result = run_pipeline(image_path)
        print("Extracted Text:", result["Text"])
        print("Detected PII:", result["PII"])
        save_pipeline_output(result)
    except FileNotFoundError as e:
        print(e)
    except Exception as e:
        print(f"An error occurred: {e}")
