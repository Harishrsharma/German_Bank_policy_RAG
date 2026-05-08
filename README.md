# German Bank Policy RAG Project

This project implements a Retrieval-Augmented Generation (RAG) pipeline to analyze changes in BaFin regulations and reconcile them with internal bank policies.

## Project Structure

- `src/`: Main source code
  - `ingestion/`: Loading PDF documents (BaFin/Internal).
  - `processing/`: Text cleaning and chunking strategies.
  - `embeddings/`: Embedding model wrappers (Ollama/Hugging Face).
  - `vector_store/`: Vector database management (ChromaDB/FAISS).
  - `retrieval/`: Search and context retrieval logic.
  - `generation/`: LLM interface and prompt engineering.
  - `pipeline.py`: Orchestrator for the entire flow.
- `configs/`: YAML configuration files.
- `prompts/`: System and user prompt templates.
- `Data/`:
  - `Bafin/`: External regulatory documents.
  - `bank_Internal_policy/`: Internal document storage.
  - `processed/`: Staging for cleaned text.
  - `vector_db/`: Persistent vector store files.
- `notebooks/`: Jupyter notebooks for experimentation.
- `tests/`: Unit tests for each module.

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Configure `.env` from `.env.example`.
3. Place PDFs in `Data/Bafin/` or `Data/bank_Internal_policy/`.
4. Run ingestion: `python src/pipeline.py --ingest`
5. Query the system: `python src/pipeline.py --query "What are the latest MaRisk changes?"`
