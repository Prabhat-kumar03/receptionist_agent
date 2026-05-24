from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

def split_text(text):
    try:
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunk_array = []
        for chunk in text_splitter.split_text(text):
            chunk_array.append(Document(page_content=chunk))
        return chunk_array
    
    except Exception as e:
        print(f"Unable to split text. Error: {e}")