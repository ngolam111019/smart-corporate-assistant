# Smart Corporate Assistant 🤖🏢

Smart Corporate Assistant is an intelligent HR/Corporate policy assistant built on a robust Retrieval-Augmented Generation (RAG) microservice architecture. It ingests corporate documents, intelligently chunks and embeds the context using Google Gemini API, and stores it in a PostgreSQL/pgvector database. 

This project is built using **FastAPI** for high-performance API endpoints and secured with **Role-Based Access Control (RBAC)**.

## 🚀 Key Features

- **Semantic Document Ingestion**: Supports parsing multi-format documents (PDF, Word, TXT) and intelligently splitting them into context-aware chunks using LlamaIndex.
- **High-Dimension Vector Storage**: Integrates with a local Dockerized PostgreSQL instance armed with the `pgvector` extension.
- **Google Gemini Integration**: Utilizes the bleeding-edge `Gemini-3.1-flash-lite` LLM and Gemini Embeddings for incredibly accurate semantic search and text generation.
- **Anti-Hallucination Constraints**: Advanced Vietnamese Prompt Engineering ensures the AI *strictly* adheres to internal data and apologizes if the information does not exist.
- **Microservice Architecture**: Fully containerized Database and RESTful APIs developed with FastAPI.
- **Role-Based Access Control (RBAC)**: 
  - `Admin`: Full rights to trigger data synchronization pipelines.
  - `Employee`: Rights to query the assistant.

## 🛠 Tech Stack

- **Backend Framework**: Python 3, FastAPI, Uvicorn
- **AI / RAG Framework**: LlamaIndex, Google Generative AI (Gemini)
- **Database**: PostgreSQL + pgvector (Dockerized)
- **Security**: Bearer Token Authentication (HTTPBearer)

## 📁 Project Structure

```text
app/
├── api/             # FastAPI Controllers & Routes
├── core/            # App Configuration & Pydantic settings
├── db/              # pgvector connection logic
├── services/        # Business logic (Chunking, Embedding, RAG Engine)
mock_data/           # Folder for raw documents (Drop your PDFs here)
tests/               # QA scripts for different pipeline phases
docker-compose.yml   # Infrastructure setup
```

## ⚙️ Local Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/smart-corporate-assistant.git
cd smart-corporate-assistant
```

### 2. Environment Variables
Create a `.env` file in the root directory and add your Google API Key:
```env
GOOGLE_API_KEY="AIzaSyYourSecretKeyHere..."
```

### 3. Start Vector Database
Make sure Docker Desktop is running, then spin up the PostgreSQL database:
```bash
docker compose up -d
```

### 4. Install Dependencies
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 5. Run the Application
```bash
python3 -m uvicorn app.main:app --reload
```

## 🎮 How to Use (Swagger UI)

Navigate to `http://127.0.0.1:8000/docs` in your browser.

1. **Authorize**: Click the 🔒 **Authorize** button.
   - Enter `admin-secret-token` to act as HR Admin.
   - Enter `employee-secret-token` to act as an Employee.
2. **Sync Data**: As an Admin, execute `POST /api/v1/admin/sync-documents` to command the AI to read all files in `mock_data`.
3. **Chat**: As an Employee, execute `POST /api/v1/chat` and ask the AI a question (e.g., *"Nếu đi trễ quá 3 lần thì phạt thế nào?"*).

---
*Built with ❤️ for Modern AI Workplaces.*
