from src.pdf_loader import extract_text
from src.text_chunker import chunk_text

text = extract_text("Document/sample.pdf")

chunks = chunk_text(text, chunk_size=500, Overlap = 100)

print("total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk[:100])