import ollama

def generate_answer(query, retrieved_chunks):
    context = "\n\n".join(
        item["chunk"] for item in retrieved_chunks
    )

    prompt = f"""
    Answer the question using ONLY the context below.

    If the answer is not present in the context,
    say you cannot find it in the document.

    Context:
    {context}

    Question:
    {query}
    """

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"]
