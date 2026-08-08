from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd
from constants import CSV_FILE_NAME, EMBEDDING_MODEL, CHROMA_DB_PATH

def create_chroma_db(csv_path:str) -> list:
    df:pd.DataFrame = pd.read_csv(csv_path)
    documents:list = []
    ids:list = []
    for i, row in df.iterrows():
        document = Document(
            page_content=row['Title'] + " " + row['Review'],
            metadata={"rating": row['Rating'], "date": row['Date']},
            id = str(i)
        )
        ids.append(str(i))
        documents.append(document)
    return documents, ids

def create_vector_store():
    vector_store = Chroma(
        collection_name="restraunt_review",
        persist_directory=CHROMA_DB_PATH,
        embedding_function=OllamaEmbeddings(model=EMBEDDING_MODEL)
    )
    return vector_store

def create_retriever(vector_store_instance):
        retriever = vector_store_instance.as_retriever(
            kwargs={"k":10}
        )
        return retriever

vector_store = create_vector_store()
if not os.path.exists(CHROMA_DB_PATH):
    documents, ids = create_chroma_db(csv_path=CSV_FILE_NAME)
    vector_store.add_documents(
        documents=documents,
        ids=ids
    )
retriever = create_retriever(vector_store_instance=vector_store)
