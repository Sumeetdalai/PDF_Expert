import pymupdf as fitz

def extract_text(pdf_path):

    print("opening")

    document = fitz.open(pdf_path)
    extracted_text = ""

    for page_number, page in enumerate(document):

        text = page.get_text()

        extracted_text += text

    document.close()
    
    return extracted_text

if __name__ == "__main__":
    print(extract_text("Documents/sample.pdf"))