
from src.pdf_loader import extract_text
from src.text_chunker import chunk_text
from src.retriever import retrieve
from src.generator import generate_answer

from sentence_transformers import SentenceTransformer
from src.vector_store import create_vector_store



pdf_path = "documents/sample.pdf"

text = extract_text(pdf_path)

if not text.strip():
    print("No text found in PDF.")
    exit()

print("PDF loaded successfully!")



chunks = chunk_text(text)

print(f"Total chunks created: {len(chunks)}")


model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

print("Embeddings generated!")



index = create_vector_store(embeddings)

print("FAISS index created!")



while True:

    query = input("\nAsk a question (type 'exit' to quit): ")

    if query.lower() == "exit":
        break

    
    retrieved_chunks = retrieve(
        query,
        model,
        index,
        chunks,
        top_k=5
    )

    
    answer = generate_answer(query, retrieved_chunks)

    print("\nAnswer:")
    print(answer)
