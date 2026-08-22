## Hybrid RAG Search & Evaluation System

A Hybrid Retrieval-Augmented Generation (RAG) system that combines BM25 keyword retrieval with dense semantic search to improve document retrieval. The system uses Cohere Rerank to identify the most relevant context before generating responses and supports conversational memory for multi-turn interactions.

The application is exposed through FastAPI REST APIs and provides an interactive Streamlit UI for querying the system. Retrieval and generation quality are evaluated using RAGAS metrics.

## 🚀 Key Features
Hybrid retrieval using BM25 keyword search + dense semantic embeddings
Cohere Rerank for improving retrieved document relevance
Conversational memory for maintaining context across multiple questions
Document processing and semantic retrieval using LangChain
Vector storage and similarity search using ChromaDB
REST API implementation using FastAPI
Interactive user interface using Streamlit
RAG pipeline evaluation using RAGAS
Evaluation using:
Faithfulness
Answer Relevancy
Context Precision
🏗️ System Architecture

## The overall workflow of the system is:

                    User Query
                        │
                        ▼
              ┌──────────────────┐
              │   Query Input    │
              │ Streamlit / API  │
              └────────┬─────────┘
                       │
                       ▼
             ┌─────────────────────┐
             │  Hybrid Retrieval   │
             └─────────┬───────────┘
                       │
              ┌────────┴────────┐
              │                 │
              ▼                 ▼
        ┌───────────┐     ┌──────────────┐
        │   BM25    │     │ Dense Search │
        │ Retrieval │     │  ChromaDB    │
        └─────┬─────┘     └──────┬───────┘
              │                  │
              └────────┬─────────┘
                       │
                       ▼
               ┌──────────────┐
               │ Cohere Rerank│
               └──────┬───────┘
                      │
                      ▼
              Relevant Context
                      │
                      ▼
               ┌────────────┐
               │     LLM    │
               └─────┬──────┘
                     │
                     ▼
              Generated Answer
                     │
                     ▼
                User Response
## 🔄 RAG Pipeline

The system follows these main steps:

Documents are loaded and processed.
Documents are split into smaller chunks.
Dense embeddings are generated for semantic retrieval.
Document embeddings are stored in ChromaDB.
BM25 is used for keyword-based retrieval.
Dense retrieval identifies semantically similar documents.
Results from both retrieval methods are combined.
Cohere Rerank reorders the retrieved documents based on relevance.
The most relevant context is passed to the LLM.
The LLM generates the final answer.
Conversational memory maintains context across multiple user queries.

## 🧠 Hybrid Retrieval
The system combines two retrieval approaches:

## BM25 Keyword Retrieval
BM25 is used to identify documents based on keyword-level matching.

This is useful when the user's query contains:
Specific technical terms
Names
Exact phrases
Domain-specific keywords
Dense Semantic Retrieval

## Dense embeddings 
Dense Embedding is used to identify documents based on semantic similarity.

This helps retrieve relevant information even when the query does not contain the exact words used in the documents.

## Why Hybrid Retrieval?

Combining BM25 and dense retrieval provides broader search coverage by taking advantage of both:

Keyword Matching
       +
Semantic Similarity
       ↓
Hybrid Retrieval
       ↓
Better Candidate Documents
## 🔎 Cohere Reranking

After retrieving candidate documents using BM25 and dense retrieval, Cohere Rerank is used to reorder the results according to their relevance to the user's query.

User Query
    ↓
BM25 + Dense Retrieval
    ↓
Candidate Documents
    ↓
Cohere Rerank
    ↓
Most Relevant Documents
    ↓
LLM
    ↓
Final Answer

This helps improve the quality of the context provided to the language model.

## 💬 Conversational Memory

The system supports conversational interactions by maintaining context from previous questions and answers.

## Example:

## User:
What is RAG?

## Assistant:
RAG stands for Retrieval-Augmented Generation...

## User:
What are its benefits?

## Assistant:
The main benefits of RAG are...

The second question can be interpreted using the context of the previous conversation.

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| RAG Framework | LangChain |
| LLM / AI Services | Cohere AI |
| Embeddings | Cohere Embeddings |
| Keyword Retrieval | BM25 |
| Vector Database | ChromaDB |
| Reranking | Cohere Rerank |
| API Framework | FastAPI |
| User Interface | Streamlit |
| Evaluation | RAGAS |
| Version Control | Git & GitHub |
