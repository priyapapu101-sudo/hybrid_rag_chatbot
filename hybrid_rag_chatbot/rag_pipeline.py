from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("COHERE_API_KEY")
google_key = os.getenv("GOOGLE_API_KEY")
# print(api_key[:8])
# print(google_key[:8])

from langchain_community.document_loaders import PyPDFLoader      #Loading PDF
loader=PyPDFLoader("hybrid_rag_chatbot/data/RAG_document.pdf")
documents=loader.load()
# print(len(documents))     #check doc length:code correct
# print(documents[0].page_content)

#Splitting texts
from langchain_text_splitters import RecursiveCharacterTextSplitter
splitter=RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=200)
chunks=splitter.split_documents(documents)
# print(len(chunks))
# print(chunks[0].page_content)
# print(chunks[0].metadata)

#Embeddings
from langchain_cohere import CohereEmbeddings
embedding=CohereEmbeddings(model="embed-english-v3.0")  # Model dimension: 1024
# print(type(embedding))

#checking of embedding:
# vector = embedding.embed_query(chunks[0].page_content)
# print(len(vector))                                  #output: 1024

#Storing all embedded into vector db
from langchain_chroma import Chroma
vectorstore=Chroma.from_documents(chunks, embedding)
# print(vectorstore)                                 #output: chroma object

#converting into retriever
vec_retriever=vectorstore.as_retriever(search_kwargs={'k':4})

#Testing semantic search
# query="What is Retrieval Augmented Generation"
# docs=vec_retriever.invoke(query)
# for doc in docs:
#     print(doc.page_content)

#or:
# for i,doc in enumerate(docs):
#     print(f"/nResult {i+1}")
#     print(doc.page_content[:200])


#BM25 retriever: Keyword based search
from langchain_community.retrievers import BM25Retriever
bm25_retriever=BM25Retriever.from_documents(chunks)
bm25_retriever.k=4

#testing bm25:
# query="What is Retrieval Augmented generation"
# docs=bm25_retriever.invoke(query)
# for i, doc in enumerate(docs):
#     print(f"/nResult {i+1}")
#     print(doc.page_content[:200])

#if needed compare both queries:
# vector_docs=vec_retriever.invoke(query)
# bm25_docs=bm25_retriever.invoke(query)
# print(vector_docs[0].page_content)
# print(bm25_docs[0].page_content)



#combine both: hybrid(ensemble)
from langchain_classic.retrievers import EnsembleRetriever
hybrid_retriever=EnsembleRetriever(retrievers=[vec_retriever,bm25_retriever],weights=[0.5,0.5])


#Till now retrival only done, moving to generation


#cohere rerank

from langchain_cohere import CohereRerank
reranker=CohereRerank(model="rerank-v3.5", top_n=4)
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model


# Initialize LLM
llm = init_chat_model(
    "google_genai:gemini-2.5-flash", temperature=0
)

from langchain_core.prompts import ChatPromptTemplate

rag_prompt = ChatPromptTemplate.from_template("""
You are an AI assistant.

Previous Conversation:
{chat_history}

Context:
{context}

Question:
{question}

Instructions:
- Use previous conversation when relevant.
- Use only the provided context.
- If the answer is not available in the context, say:
"The provided context does not contain enough information."

Answer:
""")
from langchain_core.messages import HumanMessage, AIMessage
chat_history = []

def retrieve_context(question):

    retrieved_documents = hybrid_retriever.invoke(
        question
    )

    reranked_documents = reranker.compress_documents(
        documents=retrieved_documents,
        query=question
    )

    return reranked_documents

def ask_rag(question):

    retrieved_documents = hybrid_retriever.invoke(
        question
    )

    reranked_documents = reranker.compress_documents(
        documents=retrieved_documents,
        query=question
    )

    retrieved_context = "\n\n".join(
        document.page_content
        for document in reranked_documents
    )
    history_text = "\n".join([
        f"User: {msg.content}"
        if isinstance(msg, HumanMessage)
        else f"Assistant: {msg.content}"
        for msg in chat_history
    ])

    formatted_prompt = rag_prompt.invoke(
        {
            "chat_history": history_text,
            "context": retrieved_context,
            "question": question
        }
    )

    llm_response = llm.invoke(
        formatted_prompt
    )

    chat_history.append(
        HumanMessage(content=question)
    )

    chat_history.append(
        AIMessage(content=llm_response.content)
    )

    return llm_response.content

# test:
print(
    ask_rag(
        "What is Retrieval Augmented Generation?"
    )
)
   
   

    







