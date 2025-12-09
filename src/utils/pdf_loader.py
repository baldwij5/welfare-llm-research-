"""Simple PDF loader using pdfplumber."""
import pdfplumber

def pdf_to_text(path):
    texts = []
    with pdfplumber.open(path) as pdf:
        for p in pdf.pages:
            texts.append(p.extract_text() or '')
    return '\n'.join(texts)
