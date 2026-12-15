#!/usr/bin/env python3
"""
rag_query.py
Демонстрирует, как ИИ-агент использует RAG для ответа строго на основе Ядра,
избегая галлюцинаций и соблюдая символическую гигиену.
"""
import os
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate

def query_ontocore(question: str):
    print(f"\n🔍 Онтологический запрос: '{question}'")
    
    embeddings = HuggingFaceEmbeddings(model_name="cointegrated/rubert-tiny2")
    vectorstore = Chroma(
        persist_directory="./chroma_db_ontocore",
        embedding_function=embeddings
    )
    
    llm = Ollama(model="qwen2.5:7b", temperature=0.1)
    
    prompt_template = """Ты — онтологический ассистент Лаборатории цивилизационного кода (Рунет 2.0).
Отвечай СТРОГО на основе предоставленного контекста.

ПРАВИЛА:
1. Если в контексте нет ответа, скажи: "В онтологическом ядре эта информация не зафиксирована".
2. Строго соблюдай символическую гигиену: используй только армянский символ Ա (U+0531). Латинская 'A' запрещена.
3. Избегай пассивного залога и архонтных программ.

Контекст: {context}

Вопрос: {question}
Ответ:"""
    
    PROMPT = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
    
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
        chain_type_kwargs={"prompt": PROMPT},
        return_source_documents=True
    )
    
    result = qa_chain({"query": question})
    
    print("\n📜 Ответ ИИ (на основе Ядра):")
    print(result['result'])
    
    print("\n📚 Источники из Ядра:")
    for doc in result['source_documents']:
        print(f"  - {doc.metadata.get('source')} (раздел: {doc.metadata.get('section')})")

if __name__ == "__main__":
    test_questions = [
        "В чём онтологический смысл узла 'Орда и ярлык'?",
        "Какие нарушения фиксирует L6 (Служение) архонт-фильтра?",
        "Какую онтологическую роль играет фиолетовый дельфин Таманского полуострова?"
    ]
    
    for q in test_questions:
        query_ontocore(q)
