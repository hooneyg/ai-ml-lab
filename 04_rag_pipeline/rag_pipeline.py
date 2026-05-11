from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI


class RAGPipeline:
    """
    LangChain 기반 RAG 파이프라인.
    
    백엔드 엔지니어 관점:
    - VectorDB를 일반 DB의 인덱스처럼 생각하라.
    - 임베딩은 텍스트를 고차원 공간의 좌표로 변환하는 것이다.
    - 유사도 검색(Semantic Search)은 '의미 기반 풀텍스트 검색'이다.
    """

    def __init__(self, model_name: str = "gpt-4"):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,  # 청크 경계에서 컨텍스트 유지
        )
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.llm = ChatOpenAI(model_name=model_name, temperature=0)
        self.vector_store = None

    def ingest(self, documents: list[str]) -> None:
        """문서를 청킹 후 벡터 DB에 인덱싱합니다."""
        texts = self.text_splitter.create_documents(documents)
        self.vector_store = FAISS.from_documents(texts, self.embeddings)
        print(f"✅ Indexed {len(texts)} chunks into vector store.")

    def query(self, question: str) -> str:
        """질문에 대해 RAG 기반으로 답변을 생성합니다."""
        if not self.vector_store:
            raise ValueError("문서를 먼저 ingest()해 주세요.")

        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vector_store.as_retriever(
                search_kwargs={"k": 3}  # Top-3 관련 청크 검색
            ),
        )
        return qa_chain.run(question)


if __name__ == "__main__":
    # 사용 예시
    pipeline = RAGPipeline()
    sample_docs = [
        "Spring Boot는 Java 기반의 웹 프레임워크입니다. 자동 설정과 내장 서버를 제공합니다.",
        "Clean Architecture는 비즈니스 로직을 프레임워크로부터 분리하는 설계 철학입니다.",
    ]
    pipeline.ingest(sample_docs)
    answer = pipeline.query("Clean Architecture의 핵심 개념은 무엇인가요?")
    print(f"Answer: {answer}")
