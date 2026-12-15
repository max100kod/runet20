#!/usr/bin/env python3
"""
rag_core_ingest.py
Загружает онтологическое ядро, фильтр и матрицу в локальную векторную базу (ChromaDB).
Создает суверенный источник истины для ИИ-агента.
"""
import json, os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

CORE_FILES = [
    "core/онтологическое_ядро_v2.71.json",
    "core/archontic_filter_v3.7.1.json",
    "core/matrix_12x12_v1.7.1.json",
    "core/цвет_нации_учебная_программа_v1.7.2.json",
    "core/спецификация_рунет_2_0_v1.9.1.json"
]

def load_and_chunk_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    documents = []
    for key, value in data.items():
        if isinstance(value, dict) or isinstance(value, list):
            content = json.dumps({key: value}, ensure_ascii=False, indent=2)
            documents.append({
                "page_content": content,
                "metadata": {"source": os.path.basename(filepath), "section": key}
            })
    return documents

def main():
    print("🔄 Загрузка и чанкинг онтологического ядра...")
    all_docs = []
    for file in CORE_FILES:
        if os.path.exists(file):
            docs = load_and_chunk_json(file)
            all_docs.extend(docs)
            print(f"  ✅ Загружено {len(docs)} чанков из {file}")
        else:
            print(f"  ⚠️ Файл {file} не найден. Пропускаем.")

    if not all_docs:
        print("❌ Нет данных для индексации. Проверьте пути к файлам.")
        return

    print("🧠 Создание векторного хранилища (ChromaDB)...")
    embeddings = HuggingFaceEmbeddings(model_name="cointegrated/rubert-tiny2")
    
    vectorstore = Chroma.from_documents(
        documents=[type('Doc', (), doc) for doc in all_docs],
        embedding=embeddings,
        persist_directory="./chroma_db_ontocore"
    )
    
    print("✅ Онтологическое ядро успешно проиндексировано в ./chroma_db_ontocore")

if __name__ == "__main__":
    main()
