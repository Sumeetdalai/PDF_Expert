from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

text = "Machine learning allows computer to learn form data"

embedding = model.encode(text)

print("Embedding:")
print(embedding)

print("\nEmbedder dimension:")
print(len(embedding))