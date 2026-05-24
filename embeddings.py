from langchain_huggingface import HuggingFaceEmbeddings

def generate_embeddings():
    try:
        embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return embeddings
    except Exception as e:
        print(f"Unable to process embeddings. Error: {e}")