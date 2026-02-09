from langchain_huggingface import HuggingFaceEmbeddings
from config.settings import settings

def setup_embedding_model(model_name: str = settings.EMBEDDING_MODEL):

	"""Set up the embedding model based on the provided model name."""
	return HuggingFaceEmbeddings(model_name=model_name)


