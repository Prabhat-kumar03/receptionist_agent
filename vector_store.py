from langchain_community.vectorstores import FAISS
from embeddings import generate_embeddings
embeddings = generate_embeddings()
def create_vector_store(documents):
    try:
        # embeddings = generate_embeddings()
        vector_store = FAISS.from_documents(documents, embeddings)
        return vector_store
    except Exception as e:
        print(f"Unable to create vector store. Error: {e}")
        
def save_vector_store(vector_store, file_path):
    try:
        vector_store.save_local(file_path)
        print(f"Vector store saved successfully at {file_path}")
    except Exception as e:
        print(f"Unable to save vector store. Error: {e}")

def load_vector_store(file_path):
    try:
        vector_store = FAISS.load_local(file_path, embeddings,
                                        allow_dangerous_deserialization=True)
        print(f"Vector store loaded successfully from {file_path}")
        return vector_store
    except Exception as e:
        print(f"Unable to load vector store. Error: {e}")
        
def query_vector_store(vector_store, query):
    try:
        retriever = vector_store.as_retriever(search_kwargs={"k": 3})
        results = retriever.invoke(query)
        return results
    except Exception as e:
        print(f"Unable to query vector store. Error: {e}")