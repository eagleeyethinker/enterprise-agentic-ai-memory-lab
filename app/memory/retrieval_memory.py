
from langchain_community.document_loaders import TextLoader
# RecursiveCharacterTextSplitter moved to separate package
from langchain_text_splitters.character import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings

class RetrievalMemory:
    def __init__(self):
        loader = TextLoader("data/policies.txt")
        docs = loader.load()
        splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
        split_docs = splitter.split_documents(docs)
        embeddings = OllamaEmbeddings(model="llama3")
        self.vectorstore = Chroma.from_documents(split_docs, embeddings)

    def search(self, query):
        results = self.vectorstore.similarity_search(query, k=2)
        return [r.page_content for r in results]
