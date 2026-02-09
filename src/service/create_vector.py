from service.file_handler import FileHandler
from core.retriever import Retriever
from core.char_text_splitter import Splitter
class VectorCreator:
	def __init__(self):
		self.file_handler = FileHandler()
		self.retriever = Retriever()
		

	def create_vector(self):
		chunks = self.file_handler.process_data_files()
		vector_store = self.retriever.build_hybrid_retriever(chunks)
		return vector_store