# ResearchPilot 🔬

**An AI-powered research paper assistant that helps users explore academic papers through evidence-grounded answers and page-level citations.**

## Overview

ResearchPilot is designed to make academic research easier by allowing users to upload research papers, ask questions about their contents, and retrieve relevant evidence with source references.

## Features

- **PDF Processing:** Extracts text from uploaded research papers.
- **Intelligent Retrieval:** Uses semantic embeddings and FAISS vector search to retrieve relevant passages.
- **AI-Powered Answers:** Generates answers using the Groq API, grounded in retrieved evidence.
- **Page-Level Citations:** Identifies the source paper and page number for supporting passages.
- **Multi-Paper Support:** Processes and searches multiple research papers.
- **Paper Comparison:** Helps compare information across research papers.
- **Unsupported Question Handling:** Avoids generating unsupported answers when relevant evidence is unavailable.

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| Interface | Streamlit |
| PDF Extraction | pypdf |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Search | FAISS |
| AI Answer Generation | Groq API |

## Project Structure

```text
ResearchPilot/
├── app.py
├── src/
│   ├── answer_generator.py
│   ├── chunker.py
│   ├── embedder.py
│   ├── ingestion.py
│   ├── retriever.py
│   ├── research_assistant.py
│   └── ...
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your Groq API key as an environment variable:

```bash
GROQ_API_KEY=your_api_key
```

5. Start the application:

```bash
streamlit run app.py
```

## Project Status

Core development completed. Further improvements and deployment are in progress.

## Author

Developed as a personal AI and research technology project.
