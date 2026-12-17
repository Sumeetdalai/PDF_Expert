def retrieve(query, model, index, chunks, top_k=5):

    query_embedding = model.encode([query])

    query_embedding = query_embedding.astype("float32")

    distances, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for i, idx in enumerate(indices[0]):

        if idx == -1:
            continue

        results.append({
            "chunk" : chunks[idx],
            "distance": float(distances[0][i])
        })
    return results