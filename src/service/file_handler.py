import os
import glob
from core.char_text_splitter import Splitter
from core.document_loader import DocumentLoader
from config.settings import settings



class FileHandler:
    """ FileHandler class is used to handle file operations """
    def __init__(self):
        pass

    def process_file(self, file_path):
        """ Process the file and return the split documents """
        try:
            document_loader = DocumentLoader(file_path)
            documents = document_loader.load_document()
            split_documents = Splitter.chunk_transcript(documents)
            return split_documents
        except Exception as e:
            print(f"Error processing file: {e}")
            return None

    def process_data_files(self):
        all_split_documents = []

        pattern = os.path.join(settings.DATA_DIR, "*")
        for file_path in glob.glob(pattern):
            split_documents = self.process_file(file_path)
            if split_documents:
                all_split_documents.extend(split_documents)

        return all_split_documents