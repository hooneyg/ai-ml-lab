# 🧠 AI / ML Research Lab

> **백엔드 시니어 엔지니어의 AI 탐험기**
>
> 현업 풀스택 개발자 관점에서 AI/ML 기술을 이해하고, 실제 백엔드 시스템에 통합하는 방법을 연구합니다.
> "AI를 가져다 쓰는 사람"이 아닌, **"AI가 어떻게 동작하는지 이해하고 설계하는 사람"**을 지향합니다.

---

## 🎯 Research Goals

```yaml
primary_goal: "LLM 기반 RAG 시스템을 Spring Boot 백엔드에 통합하는 아키텍처 설계"
approach:
  - "ML 기초 → Deep Learning → Transformer → LLM → RAG 순서로 Bottom-Up 학습"
  - "각 개념을 Python 코드로 직접 구현하며 이해"
  - "최종적으로 Spring Boot + FastAPI 연동 AI 서비스 아키텍처 도출"
stack:
  language: Python 3.11+
  deep_learning: PyTorch
  llm_framework: LangChain, LlamaIndex
  serving: FastAPI, Django
  vector_db: [FAISS, Qdrant, Pinecone]
  embedding: [OpenAI Embeddings, HuggingFace Sentence-Transformers]
```

---

## 📂 Repository Structure

```
ai-ml-lab/
│
├── 01_ml_fundamentals/         # ML 기초 (NumPy, Pandas, Scikit-learn)
│   ├── linear_regression.py
│   ├── classification_basics.py
│   └── feature_engineering.ipynb
│
├── 02_deep_learning/           # PyTorch 기반 딥러닝
│   ├── neural_network_basic.py
│   ├── cnn_image_classifier.py
│   └── transformer_from_scratch.py
│
├── 03_llm_studies/             # LLM 이해 및 활용
│   ├── prompt_engineering.md
│   ├── langchain_basics.py
│   └── fine_tuning_guide.md
│
├── 04_rag_pipeline/            # RAG 시스템 구현
│   ├── document_loader.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── rag_pipeline.py
│
├── 05_ai_backend_integration/  # Spring + FastAPI 연동
│   ├── fastapi_model_serving/
│   └── spring_ai_client/
│
└── docs/                       # 학습 노트 및 아키텍처 문서
    ├── transformer_architecture.md
    ├── rag_design_patterns.md
    └── ai_backend_integration.md
```

---

## 📚 Study Log

### Stage 1: ML Fundamentals ✅
- [x] NumPy / Pandas 데이터 처리
- [x] Scikit-learn 기반 분류/회귀 모델 이해
- [x] 특성 공학(Feature Engineering) 기초

### Stage 2: Deep Learning with PyTorch 🔄
- [x] 신경망(Neural Network) 기본 구조 이해
- [x] 역전파(Backpropagation) 수학적 이해
- [ ] CNN 이미지 분류기 구현
- [ ] **Transformer Architecture from Scratch** ← 진행 중

### Stage 3: LLM & Prompt Engineering 📖
- [ ] GPT 계열 아키텍처 분석
- [ ] Prompt Engineering 전략 (Zero-shot / Few-shot / Chain-of-Thought)
- [ ] LangChain을 활용한 LLM 오케스트레이션
- [ ] Fine-tuning vs Prompt Engineering 트레이드오프 분석

### Stage 4: RAG (Retrieval-Augmented Generation) 📋
- [ ] RAG 파이프라인 전체 구조 설계
- [ ] Vector DB 비교 (FAISS / Qdrant / Pinecone)
- [ ] 문서 청킹(Chunking) 전략
- [ ] Hybrid Search (Dense + Sparse) 구현

### Stage 5: AI Backend Integration 📋
- [ ] FastAPI 기반 모델 서빙 아키텍처
- [ ] Spring Boot ↔ FastAPI 연동 설계
- [ ] 비동기 AI 처리 파이프라인 (Kafka + AI Worker)

---

## 🏗 RAG Pipeline Architecture

```mermaid
graph TD
    subgraph "Indexing Pipeline (오프라인)"
        Doc[📄 원본 문서] --> Loader[Document Loader]
        Loader --> Splitter[Text Splitter\n청킹 전략]
        Splitter --> Embedding[Embedding Model\ntext-embedding-ada-002]
        Embedding --> VectorDB[(Vector Store\nQdrant / FAISS)]
    end

    subgraph "Query Pipeline (실시간)"
        Query[사용자 질문] --> QEmbed[Query Embedding]
        QEmbed --> Retriever[Semantic Retriever\nTop-K 유사 문서 검색]
        VectorDB --> Retriever
        Retriever --> Context[Retrieved Context]
        Context --> Prompt[Prompt Construction]
        Query --> Prompt
        Prompt --> LLM[LLM\nGPT-4 / Claude / 로컬 모델]
        LLM --> Answer[최종 답변]
    end
```

---

## 🔗 AI Backend Integration Architecture

```mermaid
graph LR
    subgraph "Frontend"
        UI[React / Next.js]
    end

    subgraph "Backend Gateway"
        Spring[Spring Boot API Gateway\n인증 · 라우팅 · Rate Limit]
    end

    subgraph "AI Service Layer"
        FastAPI[FastAPI AI Server\n모델 서빙 · 추론 엔진]
        RAG[RAG Pipeline\nLangChain + Vector DB]
    end

    subgraph "Infrastructure"
        Kafka[Kafka\n비동기 AI 작업 큐]
        Redis[Redis\nAI 응답 캐시]
    end

    UI --> Spring
    Spring -->|동기: 빠른 응답| FastAPI
    Spring -->|비동기: 긴 처리| Kafka
    Kafka --> FastAPI
    FastAPI --> RAG
    FastAPI --> Redis
    Redis --> Spring
```

**설계 원칙:**
- 짧은 추론 작업(< 3초): Spring → FastAPI 동기 호출
- 긴 처리 작업(문서 분석, Fine-tuning): Kafka 비동기 큐 처리
- 반복 질문 캐싱: Redis 기반 Semantic Cache (유사도 임계값)

---

## 💡 Key Concepts Cheatsheet

### Transformer 핵심 메커니즘
| 개념 | 역할 | 백엔드 개발자 관점 |
|------|------|-------------------|
| Attention | 토큰 간 연관성 계산 | DB JOIN과 유사 — 필요한 정보에 집중 |
| Embedding | 텍스트 → 벡터 변환 | 텍스트를 다차원 좌표계로 인덱싱 |
| Fine-tuning | 사전학습 모델 도메인 특화 | 범용 라이브러리를 도메인 맞춤 커스터마이징 |
| RAG | 외부 지식 검색 후 생성 | 실시간 데이터가 반영되는 동적 Context 주입 |

### RAG vs Fine-tuning 선택 기준
| 기준 | RAG | Fine-tuning |
|------|-----|-------------|
| 데이터 최신성 | ✅ 실시간 업데이트 가능 | ❌ 재학습 필요 |
| 도메인 특화 | 🔶 검색 품질에 의존 | ✅ 강한 도메인 특화 |
| 구현 비용 | ✅ 낮음 | ❌ 높음 (GPU 필요) |
| 환각(Hallucination) | ✅ 낮음 (근거 문서 제시) | 🔶 여전히 발생 가능 |

---

## 🛠 Tech Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" />
  <img src="https://img.shields.io/badge/HuggingFace-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" />
</p>

---

## 🌿 Branch Strategy

```
main  ─── 검증된 학습 결과물 (코드 + 문서)
  └── dev ─── 실험 및 구현 진행 중
        ├── feat/transformer-from-scratch
        ├── feat/rag-pipeline-v1
        └── docs/llm-prompt-strategies
```

---

*백엔드 시니어 엔지니어의 AI 여정을 기록합니다. 완벽하지 않아도, 꾸준히.*
