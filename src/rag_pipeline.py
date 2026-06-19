import os

from dotenv import load_dotenv
from google import genai
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb

load_dotenv()


class LocalRAGPipeline:

    def __init__(self):

        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        self.chroma_client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = self.chroma_client.get_or_create_collection(
            name="support_kb"
        )

    def get_embedding(self, text):

        response = self.client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
        )

        return response.embeddings[0].values

    def ingest_document(self, doc_name, content):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=400,
            chunk_overlap=40
        )

        chunks = splitter.split_text(content)

        for idx, chunk in enumerate(chunks):

            embedding = self.get_embedding(chunk)

            self.collection.add(
                ids=[f"{doc_name}_{idx}"],
                embeddings=[embedding],
                documents=[chunk],
                metadatas=[{
                    "source": doc_name
                }]
            )

    def retrieve_context(self, query, top_k=3):

        query_embedding = self.get_embedding(query)

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        retrieved = []

        if results["documents"]:

            for i in range(len(results["documents"][0])):

                retrieved.append({
                    "text": results["documents"][0][i],
                    "source": results["metadatas"][0][i]["source"]
                })

        return retrieved