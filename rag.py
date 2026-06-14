
from pathlib import Path

from openai import OpenAI
from qdrant_client import QdrantClient
from config import OPENAI_API_KEY, COLLECTION_NAME

client = OpenAI(api_key=OPENAI_API_KEY)

DB_PATH = Path(__file__).parent / "qdrant_data"


def ask_question(question):

    qdrant = QdrantClient(path=str(DB_PATH))
    
    print("\n==============================")
    print("QUESTION: " + question)
    print("==============================\n")

    embedding = client.embeddings.create(
        model="text-embedding-3-small",
        input=question
    )

    query_vector = embedding.data[0].embedding

    results = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=5
    )

    contexts = []

    print("\n========== RETRIEVED CHUNKS ==========\n")

    for idx, point in enumerate(results.points, start=1):

        chunk_text = point.payload["text"]

        contexts.append(chunk_text)

        print(f"\nChunk #{idx}")
        print(f"Score: {point.score}")

        if "document" in point.payload:
            print(f"Document: {point.payload['document']}")

        print("----------------------------------")
        print(chunk_text[:1000])
        print("----------------------------------")

    print("\n========== END CHUNKS ==========\n")

    context = "\n\n".join(contexts)

    prompt = f"""
You are an HR Policy Assistant.

Answer ONLY from the supplied context.

If the answer is unavailable say:
'I could not find that information.'

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content

    print("\n========== ANSWER ==========\n")
    print(answer)
    print("\n============================\n")

    return answer