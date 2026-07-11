# AI Policy Guardian

An enterprise-grade Cybersecurity Policy Governance application developed for the Societe Generale GenAI Hackathon.

## Features
- **Semantic Search & RAG Chatbot**: Powered by local Hugging Face models (BAAI/bge-small-en-v1.5 and Qwen2.5-3B-Instruct) and FAISS.
- **Automated Conflict & Redundancy Detection**: Compares policies to find conflicting obligations.
- **Interactive Knowledge Graph**: Visualizes policy dependencies using React Flow.
- **Compliance Mapping**: Tracks coverage for ISO 27001, GDPR, NIST, and CIS Controls.
- **Executive Summaries**: One-click PDF and CSV generation.

## How to Run

1. **Backend**:
   ```bash
   cd backend
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

2. **Frontend**:
   ```bash
   cd frontend
   npm run dev
   ```

Or use the provided `run_demo.ps1` script to launch both simultaneously.
