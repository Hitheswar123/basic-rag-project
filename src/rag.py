import os
from dotenv import load_dotenv
from groq import Groq
from constants import GROQ_MODEL, SYSTEM_PROMPT,GITHUB_RAW_URL, CHUNK_SIZE, EMBEDDING_MODEL, COLLECTION_NAME
from ingestion import load_document
from chuncking import parse_word_chucks
from indexing import indexing_using_qdrant, retrieve_from_qdrant, build_context
from sentence_transformers import SentenceTransformer
load_dotenv()

def rag(query: str, top_k: int = 5) -> str:
    """
    End-to-end RAG pipeline:
      1. Retrieve relevant chunks from Qdrant
      2. Format them as a context block
      3. Send context + query to Groq and return the answer
    """

    # Load and chunk the document
    raw_text = load_document(GITHUB_RAW_URL)
    print("..............................Document loaded. Chunking into pieces..................................")
    
    chunks = parse_word_chucks(raw_text, CHUNK_SIZE)
    chunk_texts = [chunk["content"] for chunk in chunks]
    print(f"........................{len(chunk_texts)} chunk texts are created.........................................")
    embedder = SentenceTransformer(EMBEDDING_MODEL)
    embeddings = embedder.encode(chunk_texts, show_progress_bar=True)
    print(f"......................... embedding are successful.....................................................")

    # Index the chunks in Qdrant
    indexing_using_qdrant(DIM=embedder.get_sentence_embedding_dimension(), collection_name=COLLECTION_NAME, embeddings=embeddings, chunks=chunks)
    print("...............................Indexing is successful...................................................")

    # Retrieve relevant chunks from Qdrant
    query_vector = embedder.encode(query).tolist()
    chunks = retrieve_from_qdrant(COLLECTION_NAME, query_vector, top_k)
    if not chunks:
        return "No relevant content found in the document."
    print("............................. Retrival is successful...................................................")

    # Step 2 — Build context
    context = build_context(chunks)
    print("................................ Context created.........................................................")

    # Step 3 — Generate
    user_message = f"Context:\n{context}\n\nQuestion: {query}"
    print("................................... Starting LLM..........................................................")
    groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))   # Reads GROQ_API_KEY from environment automatically
    response = groq_client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": user_message},
        ],
        temperature=0.2,   # Low = factual;  High = creative
    )
    return response.choices[0].message.content, context
if __name__ == "__main__":
    # Example query
    #query = "What is the company's policy on remote work?"
    query = input("Please enter your Query:")
    answer, context = rag(query)
    print("Answer:", answer)
    print(f"{250*'='}")
