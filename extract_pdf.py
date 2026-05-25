import sys

def extract_text():
    pdf_path = "Python Assignment -2026/Python Assignment(Delivery System).pdf"
    
    # Try using pypdf
    try:
        import pypdf
        print("--- Using pypdf ---")
        reader = pypdf.PdfReader(pdf_path)
        for i, page in enumerate(reader.pages):
            print(f"--- Page {i+1} ---")
            print(page.extract_text())
        return True
    except ImportError:
        pass

    # Try using PyPDF2
    try:
        import PyPDF2
        print("--- Using PyPDF2 ---")
        reader = PyPDF2.PdfReader(pdf_path)
        for i, page in enumerate(reader.pages):
            print(f"--- Page {i+1} ---")
            print(page.extract_text())
        return True
    except ImportError:
        pass

    # Try using pdfplumber
    try:
        import pdfplumber
        print("--- Using pdfplumber ---")
        with pdfplumber.open(pdf_path) as pdf:
            for i, page in enumerate(pdf.pages):
                print(f"--- Page {i+1} ---")
                print(page.extract_text())
        return True
    except ImportError:
        pass

    # Try using fitz (PyMuPDF)
    try:
        import fitz
        print("--- Using fitz ---")
        doc = fitz.open(pdf_path)
        for i, page in enumerate(doc):
            print(f"--- Page {i+1} ---")
            print(page.get_text())
        return True
    except ImportError:
        pass

    print("No PDF extraction library available.")
    return False

if __name__ == "__main__":
    extract_text()
