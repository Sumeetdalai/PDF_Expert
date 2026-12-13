from src.pdf_loader import extract_text
from src.text_chunker import chunk_text

text = extract_text("Documents/sample.pdf")

chunks = chunk_text(text, chunk_size=500, chunk_overlap=100)

print("total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk[:100])
    print("chunk length:", len(chunk))


print("\n ---validation---")

assert len(text) > 0, "no text"
assert len(chunks) > 0, "no chunks"

print("pdf extraction")
print("chunk generation")

print("\n all tests completed!")
