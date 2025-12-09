
import re
from nltk.corpus import words
from spellchecker import SpellChecker

# Initialize spell checker and word list
spell = SpellChecker()
english_words = set(words.words())

def remove_artifacts(text):
    """
    Removes stray characters and symbols that are not typically part of natural language.
    """
    # Remove special characters, numbers, and punctuation, keeping only letters and spaces
    cleaned_text = re.sub(r'[^a-zA-Z\s]', '', text)
    return cleaned_text

def fix_broken_words(text):
    """
    Attempts to fix broken words by combining hyphenated words or common OCR errors.
    This is a basic implementation and can be expanded.
    """
    # Replace hyphen followed by newline (or space) with no space
    cleaned_text = re.sub(r'-\s*\n', '', text)
    cleaned_text = re.sub(r'-\s', '', cleaned_text)
    return cleaned_text

def spell_check_text(text):
    """
    Corrects misspelled words in the text.
    """
    corrected_words = []
    for word in text.split():
        corrected_word = spell.correction(word)
        if corrected_word is not None:
            corrected_words.append(corrected_word)
        else:
            corrected_words.append(word) # Retain original word if no correction found
    return " ".join(corrected_words)

def clean_text(text):
    """
    Applies a series of cleaning operations to the extracted text.
    """
    cleaned = remove_artifacts(text)
    cleaned = fix_broken_words(cleaned)
    cleaned = spell_check_text(cleaned)
    return cleaned
