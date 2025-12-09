# OCR and PII Extraction Pipeline for Handwritten Documents
Inputs Images:-
![page_30](https://github.com/user-attachments/assets/2dbca6df-d338-4d13-b039-a28d525596b6)
Outputs:-
<img width="1461" height="606" alt="image" src="https://github.com/user-attachments/assets/b9aa7b6d-dc3d-4293-9f05-adc438eb6233" />

Output Jason File:-
{
    "Text": "P No OF MEDICAL SCIENCES SUM HOSPITAL PLAN OF INSTITUTE Faculty of Medical Sciences ina M siesta ANUSANDHAN DEEMED TO BE UNIVERSITY K baling naga Bhubaneswar mil PROGRESS REPORT Age Sex Restraints patient Name N the Y Bed No hid No kept Invesligalicn advised i'd No cB add see PROGRESS NOTES TREATMENTIADVICE DATE TIME kit of V Lr din a dir p need TWIfTrIN k T pr too m TI v of pcusunauyt Jut T lug Ln L camp sang mental Blnnvidu real enroll Duylntiol y U is V of I TUt Isamuam fad p IN pAn R roily lavinia Tl i LU it its me take up up ma eD no c T bun R w T the twit up of to n let love Corsiislcncy normal sort try pie Liquid Type normal diabetic Low so to other PevontveCare To n i f Relgieiices TL taxi c Resident signature Ci FIll panic up fatter mobile No prut we amen Dale ionize tax moufntpn cold the CARE kudu up navy reason TrejiIert in lily it m in alert aft vacs p ok Tube Feeds facing k reason punch try won deep hack jams Lu consultant signature Full name lin die Te",
    "PII": [
        {
            "type": "ORG",
            "value": "INSTITUTE Faculty of Medical Sciences"
        },
        {
            "type": "ORG",
            "value": "ANUSANDHAN DEEMED TO BE UNIVERSITY K"
        },
        {
            "type": "PERSON",
            "value": "Bhubaneswar"
        },
        {
            "type": "PERSON",
            "value": "Invesligalicn"
        },
        {
            "type": "PERSON",
            "value": "V Lr"
        },
        {
            "type": "PERSON",
            "value": "Jut"
        },
        {
            "type": "ORG",
            "value": "Ln L"
        },
        {
            "type": "ORG",
            "value": "Blnnvidu"
        },
        {
            "type": "ORG",
            "value": "Duylntiol"
        },
        {
            "type": "ORG",
            "value": "ma eD"
        },
        {
            "type": "ORG",
            "value": "PevontveCare"
        },
        {
            "type": "ORG",
            "value": "Relgieiices TL"
        },
        {
            "type": "PERSON",
            "value": "Ci FIll"
        },
        {
            "type": "ORG",
            "value": "Dale"
        },
        {
            "type": "ORG",
            "value": "CARE"
        },
        {
            "type": "ORG",
            "value": "navy"
        },
        {
            "type": "ORG",
            "value": "TrejiIert"
        },
        {
            "type": "PERSON",
            "value": "Lu"
        },
        {
            "type": "PERSON",
            "value": "Full"
        },
        {
            "type": "PERSON",
            "value": "lin"
        }
    ]
}





## Project Description
This project implements an end-to-end pipeline for Optical Character Recognition (OCR) and Personally Identifiable Information (PII) extraction from handwritten JPEG documents. The system is designed to process various handwritten styles, including clinic-style notes, forms, and prescriptions, and to accurately identify sensitive information while ensuring data privacy.

## Features
- **Image Pre-processing**: Deskews and straightens slightly tilted images, and enhances image quality (contrast, brightness) to optimize OCR performance.
- **OCR (Optical Character Recognition)**: Extracts text from handwritten JPEG images using EasyOCR, capable of handling different handwriting styles.
- **Text Cleaning**: Post-OCR processing to remove unnecessary artifacts, fix broken words, and perform basic spell-checking.
- **PII Detection**: Identifies sensitive information such as names, contact details, dates of birth, and medical records using a combination of regular expressions and spaCy's Named Entity Recognition (NER).
- **Structured Output**: Provides cleaned, extracted text and a list of detected PII with their respective types in a JSON format.

## Pipeline Overview
The pipeline follows a sequential process:
1.  **Input (JPEG Image)**: A handwritten document in JPEG format.
2.  **Pre-processing**: Applies deskewing and image enhancement techniques.
3.  **OCR**: Extracts raw text from the pre-processed image.
4.  **Text Cleaning**: Refines the extracted text by removing noise and correcting errors.
5.  **PII Detection**: Scans the cleaned text for personally identifiable information.
6.  **Output**: Generates a JSON file containing the cleaned text and a structured list of detected PII.

## Setup and Installation

### 1. Clone the Repository (if applicable)
```bash
git clone <repository_url>
cd <repository_directory>
```

### 2. Install Required Python Libraries
Ensure you have Python (3.8+) installed. Then, install the necessary libraries using pip:
```bash
pip install opencv-python Pillow pytesseract easyocr spacy nltk pyspellchecker
```

### 3. Download spaCy and NLTK Models
Download the English language model for spaCy and the `words` corpus for NLTK:
```bash
python -m spacy download en_core_web_sm
python -m nltk.downloader words
```

## Usage

To run the pipeline on a handwritten JPEG document:

1.  Place your JPEG image (e.g., `page_30.jpg`) in the same directory as the `pipeline.py` script, or provide the full path to your image.

2.  Open the `pipeline.py` file and modify the `image_path` variable in the `if __name__ == "__main__":` block to point to your image:

    ```python
    if __name__ == "__main__":
        image_path = "page_30.jpg"  # Change this to your image file
        try:
            result = run_pipeline(image_path)
            print("Extracted Text:", result["Text"])
            print("Detected PII:", result["PII"])
            save_pipeline_output(result)
        except FileNotFoundError as e:
            print(e)
        except Exception as e:
            print(f"An error occurred: {e}")
    ```

3.  Run the `pipeline.py` script from your terminal:

    ```bash
    python pipeline.py
    ```

## Output Structure
The pipeline will print the extracted text and detected PII to the console and save it to a JSON file named `pipeline_output.json` in the same directory. The JSON output will have the following structure:

```json
{
    "Text": "Cleaned text from the document.",
    "PII": [
        {
            "type": "Name",
            "value": "Santosh Pradhan"
        },
        {
            "type": "Medication",
            "value": "Inj. Thiamine"
        }
        // ... other detected PII
    ]
}
```

## Future Improvements
- **Enhanced OCR Accuracy**: Explore fine-tuning OCR models or using more advanced models specifically trained for diverse handwritten styles.
- **Advanced Text Cleaning**: Implement context-aware spell-checking and grammar correction, potentially using language models.
- **Domain-Specific PII Detection**: Develop more robust regex patterns and consider training custom Named Entity Recognition (NER) models using medical datasets for higher accuracy in identifying medical PII.
- **Error Handling and Logging**: Improve error handling and add comprehensive logging for better debugging and monitoring.
- **Performance Optimization**: Optimize image processing and OCR steps for faster execution on large datasets.
