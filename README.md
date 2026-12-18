# PDF_Expert
# PDF Expert — Local PDF RAG Chatbot

A terminal-based AI chatbot that allows users to ask questions about PDF documents and receive context-aware answers using Retrieval-Augmented Generation (RAG).

Built using Python, FAISS, Sentence Transformers, and Ollama, this project runs locally without requiring paid LLM API credits or an OpenAI API key.

## Features

- Extract text from PDF documents.
- Split extracted text into smaller overlapping chunks.
- Generate semantic embeddings using Sentence Transformers.
- Store and search embeddings using FAISS.
- Retrieve the top 5 most relevant chunks for a query.
- Generate context-aware answers using a locally running Qwen model.
- Run completely through the terminal.
- No paid API or OpenAI API key required.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Ollama | Local LLM inference |
| Qwen 2.5 3B | Language model |
| NumPy | Numerical operations |

## RAG Architecture

```text
             PDF Document
                   |
                   v
             Text Extraction
                   |
                   v
                Chunking
                   |
                   v
            Text Embeddings
                   |
                   v
              FAISS Index
                   |
                   |
User Question -----+
       |
       v
Question Embedding
       |
       v
Similarity Search
       |
       v
Top 5 Relevant Chunks
       |
       v
     Ollama
       |
       v
  Generated Answer
```

## Project Structure

```text
PDF_Expert/
│
├── documents/
│   └── sample.pdf
│
├── src/
│   ├── __init__.py
│   ├── pdf_loader.py
│   ├── text_chunker.py
│   ├── embedder.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── generator.py
│
├── test_rag.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sumeetdalai/PDF_Expert.git
cd PDF_Expert
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama:

https://ollama.com/download

Pull and run the Qwen model:

```bash
ollama run qwen2.5:3b
```

### 5. Add your PDF

Place your PDF document inside the `documents/` folder and name it:

```text
sample.pdf
```

### 6. Run the chatbot

```bash
python test_rag.py
```

You can now ask questions about your PDF directly through the terminal.

Type `exit` to stop the chatbot.

## How It Works

1. **PDF Extraction:** PyMuPDF extracts text from the PDF.
2. **Chunking:** Text is divided into smaller chunks with overlapping content.
3. **Embedding Generation:** Sentence Transformers converts chunks into 384-dimensional numerical vectors using `all-MiniLM-L6-v2`.
4. **Vector Storage:** FAISS stores the embeddings using `IndexFlatL2`.
5. **Retrieval:** The user's question is embedded and compared against stored vectors to retrieve the top 5 relevant chunks.
6. **Answer Generation:** Ollama uses Qwen 2.5 3B to generate an answer based on the retrieved context.

## Current Project Status

**Completed:** Basic local PDF RAG chatbot with terminal-based interaction.

## Future Improvements

- [ ] Add conversation history.
- [ ] Implement persistent vector storage.
- [ ] Add PDF page-level source citations.
- [ ] Improve chunking strategies.
- [ ] Implement reranking for better retrieval.
- [ ] Support multiple PDF documents.
- [ ] Build a Streamlit web interface.

## Author

**Sumeet Dalai**

GitHub: [@Sumeetdalai](https://github.com/Sumeetdalai)

---

