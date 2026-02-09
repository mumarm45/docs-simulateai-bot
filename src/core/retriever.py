import os
from langchain_chroma import Chroma
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers.ensemble import EnsembleRetriever
from core.embedding import setup_embedding_model
from config.settings import settings
import logging

logger = logging.getLogger(__name__)


class Retriever:
    def __init__(self):
        self.embeddings = setup_embedding_model()
        self.vector_store = None
        self.bm25_retriever = None
        self.hybrid_retriever = None

    def build_or_load_vector_store(self, chunks):
        """Load existing Chroma DB if present, otherwise build and persist it."""
        CHROMA_PATH = settings.CHROMA_PATH
        if os.path.exists(CHROMA_PATH):
            logger.info("Loading existing Chroma DB...")
            self.vector_store = Chroma(
                persist_directory=CHROMA_PATH,
                embedding_function=self.embeddings
            )
        else:
            logger.info("Building new Chroma DB...")
            self.vector_store = Chroma.from_documents(
                documents=chunks,
                embedding=self.embeddings,
                persist_directory=CHROMA_PATH
            )

        return self.vector_store

    def build_bm25_retriever(self, chunks, k=4):
        """BM25 must always be rebuilt from chunks (in-memory)."""
        logger.info("Building BM25 retriever...")
        bm25 = BM25Retriever.from_documents(chunks)
        bm25.k = k
        return bm25

    def build_hybrid_retriever(self, chunks, vector_k=4, bm25_k=4):
        """
        Build or load Chroma + rebuild BM25 + combine them into EnsembleRetriever.
        """
        try:
            vector_store = self.build_or_load_vector_store(chunks)
            vector_retriever = vector_store.as_retriever(
                search_kwargs={"k": vector_k}
            )

            bm25_retriever = self.build_bm25_retriever(chunks, k=bm25_k)

            self.hybrid_retriever = EnsembleRetriever(
                retrievers=[bm25_retriever, vector_retriever],
                weights=[0.5, 0.5]
            )

            logger.info("Hybrid retriever built successfully.")
            return self.hybrid_retriever

        except Exception as e:
            logger.error(f"Failed to build hybrid retriever: {e}")
            raise
