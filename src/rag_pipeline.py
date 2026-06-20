import os
import chromadb

from google import genai
from langchain_text_splitters import RecursiveCharacterTextSplitter

class LocalRAG:

    def __init__(self):

        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        self.chroma = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = self.chroma.get_or_create_collection(
            name="support_docs"
        )

    def embedding(self, text):

        result = self.client.models.embed_content(
    model="gemini-embedding-001",
    contents=text
)

        return result.embeddings[0].values

    def ingest(self):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        for file in os.listdir("data"):

            path = os.path.join("data", file)

            with open(path, "r", encoding="utf-8") as f:

                text = f.read()

            chunks = splitter.split_text(text)

            for i, chunk in enumerate(chunks):

                self.collection.add(
                    ids=[f"{file}_{i}"],
                    documents=[chunk],
                    embeddings=[self.embedding(chunk)],
                    metadatas=[{"source": file}]
                )

    def retrieve(self, query):

        query_vector = self.embedding(query)

        results = self.collection.query(
            query_embeddings=[query_vector],
            n_results=3
        )

        chunks = []

        for i in range(
            len(results["documents"][0])
        ):

            chunks.append(
                {
                    "text":
                    results["documents"][0][i],

                    "source":
                    results["metadatas"][0][i]["source"],

                    "score":
                    1 - results["distances"][0][i]
                }
            )

        return chunks