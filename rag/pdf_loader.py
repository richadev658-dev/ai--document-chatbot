from pypdf import PdfReader

def load_pdf(file):

    try:
        reader = PdfReader(file, strict=False)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text

        return text

    except Exception as e:
        print("PDF Error:", e)
        return ""