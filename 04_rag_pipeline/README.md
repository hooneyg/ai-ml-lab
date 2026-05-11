# 04_rag_pipeline — RAG 시스템 구현

## 아키텍처

```
Document → Chunking → Embedding → VectorDB
                                     ↓
Query → QueryEmbedding → Retrieval → PromptConstruction → LLM → Answer
```

## 핵심 컴포넌트

1. **Document Loader**: 다양한 포맷(PDF, TXT, Markdown) 문서 로딩
2. **Text Splitter**: 의미 단위 청킹 (RecursiveCharacterTextSplitter)
3. **Embedding Model**: 텍스트 → 벡터 변환 (OpenAI / HuggingFace)
4. **Vector Store**: 벡터 저장 및 유사도 검색 (FAISS / Qdrant)
5. **LLM**: 검색된 컨텍스트 기반 답변 생성
