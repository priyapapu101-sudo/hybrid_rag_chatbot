from fastapi import FastAPI
from pydantic import BaseModel

from hybrid_rag_chatbot.rag_pipeline import ask_rag

app = FastAPI()

# Request Schema
class QueryRequest(BaseModel):
    question: str

# Response Schema
class QueryResponse(BaseModel):
    answer: str
@app.post("/ask",response_model=QueryResponse)
def ask_question(request: QueryRequest):

    answer = ask_rag(
        request.question
    )

    return QueryResponse(answer= answer)

@app.get("/")
def home():
    return {"message": "Hybrid RAG API Running"}

# @app.post("/ask", response_model=QueryResponse)
# def ask_question(request: QueryRequest):

#     question = request.question

#     # --------------------------------------
#     # Hybrid Retrieval
#     # --------------------------------------

#     retrieved_documents = hybrid_retriever.invoke(
#         question
#     )

#     # --------------------------------------
#     # Cohere Rerank
#     # --------------------------------------

#     reranked_documents = reranker.compress_documents(
#         documents=retrieved_documents,
#         query=question
#     )

#     # --------------------------------------
#     # Context Creation
#     # --------------------------------------

#     retrieved_context = "\n\n".join(
#         document.page_content
#         for document in reranked_documents
#     )

#     # --------------------------------------
#     # Prompt
#     # --------------------------------------

#     formatted_prompt = rag_prompt.invoke(
#         {
#             "chat_history": "",
#             "context": retrieved_context,
#             "question": question
#         }
#     )

#     # --------------------------------------
#     # Gemini Response
#     # --------------------------------------

#     llm_response = llm.invoke(
#         formatted_prompt
#     )

#     return QueryResponse(
#         answer=llm_response.content
#     )