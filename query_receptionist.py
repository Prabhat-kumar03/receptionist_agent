from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
from extract_pdf import extract_pdf_data
from text_splitter import split_text
from vector_store import create_vector_store, save_vector_store, load_vector_store, query_vector_store
from prompts import system_prompt, welcome_prompt

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY is not set in the environment variables.")
def query_receptionist_agent(user_query):
    llm = ChatGoogleGenerativeAI(model="models/gemini-2.5-flash", temperature=0.7)

    welcome_response = llm.invoke(welcome_prompt)
    print(welcome_response.content)
    # user_query = input()

    pdf = extract_pdf_data("Receptionist_knowledge_base.pdf")
    chunks = split_text(pdf)
    vector_store = create_vector_store(chunks)
    save_vector_store(vector_store, "faiss_index")
    loaded_vector_store = load_vector_store("faiss_index")
    retrieved_docs = query_vector_store(loaded_vector_store, user_query)

    final_response = llm.invoke(system_prompt.format(retrieved_docs=retrieved_docs, user_query=user_query))
    return final_response.content