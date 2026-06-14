from pathlib import Path
import uuid

from pypdf import PdfReader
from openai import OpenAI
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

from config import OPENAI_API_KEY, COLLECTION_NAME


client = OpenAI(api_key=OPENAI_API_KEY)

DB_PATH = Path(__file__).parent / "qdrant_data"

qdrant = QdrantClient(path=str(DB_PATH))


# Create collection if it doesn't exist
try:
    qdrant.get_collection(COLLECTION_NAME)
except Exception:
    qdrant.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=1536,
            distance=Distance.COSINE
        )
    )


def chunk_text(text, chunk_size=1000, overlap=200):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


points = []

pdf_files = Path("documents").rglob("*.pdf")

for pdf_path in pdf_files:

    print(f"Processing: {pdf_path.name}")

    reader = PdfReader(str(pdf_path))

    full_text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            full_text += page_text + "\n"

    chunks = chunk_text(full_text)

    print(f"Found {len(chunks)} chunks")

    for index, chunk in enumerate(chunks):

        embedding = client.embeddings.create(
            model="text-embedding-3-small",
            input=chunk
        )

        vector = embedding.data[0].embedding

        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector=vector,
                payload={
                    "text": chunk,
                    "document": pdf_path.name,
                    "chunk_number": index
                }
            )
        )

if points:

    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

print(f"Successfully ingested {len(points)} chunks")

qdrant.close()