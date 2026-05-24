import PyPDF2 
# from langchain.document_loaders import PyPDFLoader

def extract_pdf_data(file_path):
    try:
        with open(file_path,"rb") as file:
            reader = PyPDF2.PdfReader(file)
            pdf_data = ""
            
            for page in reader.pages:
                text = page.extract_text() or ""
                pdf_data += text 
            
            return pdf_data
        
    except Exception as e:
        print(f"Unable to extract text from PDF. Error: {e}")
        