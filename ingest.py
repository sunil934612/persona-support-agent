from dotenv import load_dotenv

load_dotenv()

from src.rag_pipeline import LocalRAG

rag = LocalRAG()

rag.ingest()

print("Documents Indexed Successfully")