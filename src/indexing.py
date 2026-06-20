from qdrant_client import QdrantClient
from qdrant_client.models import(
    Distance,
    VectorParams,
    Filter,
    FieldCondition,
    PointStruct,
    MatchValue,
)
client = QdrantClient(path="./qdrant_data")
def indexing_using_qdrant(DIM: int, collection_name: str, embeddings: list, chunks: list):
    client.recreate_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=DIM, distance=Distance.COSINE),
    )
    points=[
        PointStruct(
            id=idx,
            vector=embedding.tolist(),
            payload={
                "content": chunk["content"],
            },
        )        for idx, (embedding, chunk) in enumerate(zip(embeddings, chunks))
    ]
    client.upsert(
        collection_name=collection_name, 
        points=points,
        wait=True,
        )

def retrieve_from_qdrant(
        collection_name: str,
        query_vector,
        top_k: int) -> list[dict]:
    """
    Embed the query and return the top-k most similar chunks.

    Args:
        query          : User's question.
        top_k          : Number of chunks to return.
        section_filter : Optional H2 heading to restrict the search scope.
    """
    search_result = client.query_points(
        collection_name=collection_name,
        query=query_vector,
        limit=top_k,
        with_payload=True,
    )
    return [{**hit.payload, "score": round(hit.score, 4)} for hit in search_result.points]

def build_context(retrieved_chunks: list[dict]) -> str:
    parts = []
    for i, chunk in enumerate(retrieved_chunks, 1):
        parts.append(f"[Source {i}]\n{chunk['content']}")
    return "\n\n---\n\n".join(parts)