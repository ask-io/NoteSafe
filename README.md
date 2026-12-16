# NoteSafe

**A privacy-first, local AI knowledge assistant.**

NoteSafe lets you chat with your documents using locally running AI models. Upload PDFs and text files, ask questions, and receive answers grounded in your documents with source references.

## Features

- Upload and manage PDF and TXT documents.
- Extract and process document content locally.
- Search documents using semantic similarity.
- Ask questions using retrieval-augmented generation (RAG).
- Get answers with document and page references.
- Keep your documents and AI processing on your own machine.

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | React, Tailwind CSS |
| Backend | Python, FastAPI |
| AI runtime | Ollama |
| Embeddings | Sentence Transformers |
| Vector database | ChromaDB |
| Metadata database | SQLite |
| PDF processing | PyMuPDF |

## Project Status

NoteSafe is currently under active development. The initial frontend and backend scaffolding are in place.

## Privacy

NoteSafe is designed to work locally. Your documents are not intentionally sent to external AI APIs.

## License

To be decided.