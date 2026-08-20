from datasets import Dataset

from ragas import evaluate

from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision
)
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from hybrid_rag_chatbot.rag_pipeline import (
    ask_rag,
    retrieve_context
)

questions = [

    "What is Retrieval Augmented Generation?",

    "How does RAG reduce hallucinations?",

    "What are the main components of RAG?",

    "What is retrieval granularity?"
]

ground_truths = [

    "RAG combines retrieval and generation using external knowledge.",

    "RAG reduces hallucinations by grounding responses in retrieved documents.",

    "The main components are retriever and generator.",

    "Retrieval granularity refers to the size of retrieved units."
]

answers = []

contexts = []

for question in questions:

    docs = retrieve_context(question)

    context = [
        doc.page_content
        for doc in docs
    ]

    answer = ask_rag(question)

    answers.append(answer)

    contexts.append(context)

dataset = Dataset.from_dict(
    {
        "question": questions,
        "answer": answers,
        "contexts": contexts,
        "ground_truth": ground_truths
    }
)
evaluator_llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")
evaluator_embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")

result = evaluate(
    dataset=dataset,
    metrics=[
        faithfulness,
        answer_relevancy,
        context_precision
    ],
    llm=evaluator_llm,
    embeddings=evaluator_embeddings
)


print(result)