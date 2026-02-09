import logging
from langchain_text_splitters import RecursiveCharacterTextSplitter

logger = logging.getLogger(__name__)
"""
Splitter module for AI Content Processor.
This module provides functionality to split large text documents into smaller chunks for processing."""


class Splitter:
    def __init__(self):
        pass
    @staticmethod
    def chunk_transcript(documents, chunk_size=200, chunk_overlap=20):
        logger.info(f"Chunking transcript with chunk_size={chunk_size}, chunk_overlap={chunk_overlap}")
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

        chunks = text_splitter.split_documents(documents)
        return chunks
