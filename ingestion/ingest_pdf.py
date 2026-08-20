import os

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

print(api_key[:10])

import os

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv(
    "GOOGLE_API_KEY"
)





from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    r"C:\\Users\\Priya\\Downloads\\sample.pdf"
)

documents = loader.load()

print("Length of documents:", len(documents))


from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(
    documents
)

print("Chunks:",len(chunks))

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

from langchain_chroma import Chroma

vector_store = Chroma(
    collection_name="pdf_collection",
    embedding_function=embeddings,
)
vector_store.add_documents(chunks)
print(type(vector_store))
results = vector_store.similarity_search(
    "What is RAG?",
    k=2
)

if results:
    print(results[0].page_content)
else:
    print("No results found")