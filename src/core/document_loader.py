from langchain_community.document_loaders import PyPDFLoader, TextLoader
import os
import logging
logger = logging.getLogger(__name__)

"""Document Loader module for AI Content Processor.
This module provides functionality to load documents of various formats (PDF, TXT, Markdown) and prepare them for processing."""
class DocumentLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.file_extension = os.path.splitext(file_path)[1].lower()
    def load_document(self):
        logger.info(f"Loading document: {self.file_path} with extension: {self.file_extension}")
        if self.file_extension == '.pdf':
            loader = PyPDFLoader(self.file_path)
        elif self.file_extension == '.txt':
            loader = TextLoader(self.file_path)
        elif self.file_extension == '.md':
            loader = TextLoader(self.file_path)
        else:
            raise ValueError(f"Unsupported file type: {self.file_extension}")
        logger.info(f"Document loaded successfully: {self.file_path}")
        document = loader.load()
        return document
        