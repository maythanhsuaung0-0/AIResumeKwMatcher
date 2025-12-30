import pdfplumber
from docx import Document
from nltk.corpus import stopwords
import nltk
nltk.download('stopwords')


def clean_raw_data(data):
    lower = data.lower()
    # check if contains only space or alphanumeric 
    # no special letters 
    alphabets_only = ''.join(s for s in lower if s.isalnum() 
                             or s.isspace())
    word_list = alphabets_only.split()
    stop_words = set(stopwords.words('english'))
    filtered_words = [word for word in word_list if word not in stop_words]
    cleaned = ' '.join(filtered_words)
    return cleaned


def extract_text_from_pdf(file_path):
    with pdfplumber.open(file_path) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text()+"\n"
        return text.strip()


def extract_text_from_docx(file_path):
    document = Document(file_path)
    fullText = []
    for para in document.paragraphs:
        fullText.append(para)
    return '\n'.join(fullText)
