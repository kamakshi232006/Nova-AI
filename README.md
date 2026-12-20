[Nova-AI-README.md](https://github.com/user-attachments/files/36609984/Nova-AI-README.md)
<div align="center">

# ✨ Nova AI

### Your personal document knowledge workspace

**Upload your documents. Ask natural-language questions. Get answers grounded in your files, with source citations.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Next.js](https://img.shields.io/badge/Frontend-Next.js_15-000000?logo=nextdotjs&logoColor=white)](https://nextjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Gemini](https://img.shields.io/badge/AI-Google_Gemini-4285F4?logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![FAISS](https://img.shields.io/badge/Vector_Search-FAISS-00599C)](https://github.com/facebookresearch/faiss)
[![License](https://img.shields.io/badge/License-See_LICENSE-blue)](LICENSE)

<br />

<img src="frontend/public/readme-hero-banner.jpg" alt="Nova AI document knowledge workspace" width="100%" />

<br />

[Features](#-features) · [Architecture](#-how-it-works) · [Local setup](#-run-locally-on-windows) · [Configuration](#-configuration-reference) · [API](#-api-reference) · [Deployment](#-deploy-your-own-instance)

</div>

---

## 📖 Overview

**Nova AI** is a Retrieval-Augmented Generation (RAG) application that turns your personal documents into a searchable knowledge workspace. Upload PDF, TXT, or DOCX files, allow the application to extract and index their content, and ask questions in natural language.

Instead of treating the language model as the source of truth, Nova AI retrieves relevant passages from your indexed documents and supplies those passages as context to Google Gemini. Answers include source references so you can trace information back to the uploaded material. When the available document context is insufficient, the assistant is instructed to say so rather than invent document-specific facts.

The project is built as a separate **Next.js frontend** and **FastAPI backend**. FAISS is the default local vector store; Pinecone is available as an optional cloud vector-store provider.

> **Product naming note:** The user-facing application is named **Nova AI**. Some internal package names, API metadata, and environment-variable prefixes still use the earlier name `NexusAI`.

## 📚 Table of contents

- [Features](#-features)
- [Technology stack](#-technology-stack)
- [How it works](#-how-it-works)
- [Run locally on Windows](#-run-locally-on-windows)
  - [Prerequisites](#1-prerequisites)
  - [Clone the repository](#2-clone-the-repository)
  - [Configure the backend](#3-configure-the-backend)
  - [Start the backend](#4-start-the-backend)
  - [Configure the frontend](#5-configure-the-frontend)
  - [Start the frontend](#6-start-the-frontend)
  - [Verify the application](#7-verify-the-application)
- [Configuration reference](#-configuration-reference)
- [Document processing and workspace limits](#-document-processing-and-workspace-limits)
- [API reference](#-api-reference)
- [Project structure](#-project-structure)
- [Testing and quality checks](#-testing-and-quality-checks)
- [Deploy your own instance](#-deploy-your-own-instance)
- [Troubleshooting](#-troubleshooting)
- [Security notes](#-security-notes)
- [Further documentation](#-further-documentation)
- [License](#-license)

## 🚀 Features

### Document knowledge management

- **Multi-format upload:** Add PDF, plain-text (`.txt`), and Microsoft Word (`.docx`) documents.
- **Text extraction:** Extract readable text and document metadata before indexing.
- **Document library:** View uploaded documents, processing state, and indexing information.
- **Document operations:** Inspect document details, preview extracted source snippets, and remove documents.
- **Indexing lifecycle:** Track whether a document is uploaded, indexed, or has failed during processing.
- **Upload validation:** Validate supported extensions, MIME types, empty files, and maximum upload size.

### Retrieval-augmented question answering

- **Grounded answers:** Retrieve relevant document chunks before asking Gemini to generate an answer.
- **Source citations:** Return source information such as document name and page/chunk references with the answer.
- **Streaming responses:** Stream answer tokens to the chat interface using Server-Sent Events (SSE).
- **Semantic search:** Find relevant passages using vector similarity rather than relying only on exact keyword matches.
- **Insufficient-context handling:** The assistant is instructed to say when an answer cannot be determined from the indexed documents.
- **Index rebuild:** Re-embed documents in the FAISS index when the embedding model changes.

### Workspace and productivity

- **Saved conversations:** Save, revisit, and resume up to 15 conversations in a browser workspace.
- **PDF workspace limit:** Keep up to 15 PDFs in a workspace. When another PDF is uploaded at the limit, the oldest PDF is replaced.
- **Workspace separation:** The frontend creates a browser workspace identifier and sends it to the backend using the `X-User-ID` header.
- **Voice interaction:** Use speech input and spoken responses, with selectable voice options, in supported browsers.
- **Themes:** Switch between light and dark appearance.
- **Chat export:** Export a conversation as a PDF from the client interface.
- **Responsive interface:** Use the workspace across desktop and smaller browser viewports.

> **Workspace behavior:** Nova AI does not currently provide account-based sign-in or automatic cross-device synchronization. To reopen the same workspace, use the same browser profile and the same site origin (the exact hostname and protocol). The workspace identifier is stored in browser `localStorage`; clearing that browser storage or switching browser profiles creates a different workspace identity.

## 🧰 Technology stack

The links below open the official documentation or project pages.

| Layer | Technology | Purpose |
|---|---|---|
| Frontend framework | [Next.js 15](https://nextjs.org/docs) | React application, routing, and production build |
| UI library | [React 18](https://react.dev/learn) | Component-based user interface |
| Language | [TypeScript](https://www.typescriptlang.org/docs/) | Typed frontend code |
| Styling | [Tailwind CSS](https://tailwindcss.com/docs) | Utility-first styling and responsive layouts |
| Motion and visuals | [Framer Motion](https://motion.dev/docs) · [Three.js](https://threejs.org/docs/) | UI animation and 3D visual elements |
| Backend framework | [FastAPI](https://fastapi.tiangolo.com/) | Asynchronous Python API |
| ASGI server | [Uvicorn](https://www.uvicorn.org/) | Local and production API server |
| Data validation | [Pydantic](https://docs.pydantic.dev/) | Request, response, and settings validation |
| AI / LLM | [Google Gemini](https://ai.google.dev/gemini-api/docs) | Answer generation |
| Embeddings | [Gemini Embeddings](https://ai.google.dev/gemini-api/docs/embeddings) | Convert document chunks and questions into vectors |
| RAG utilities | [LangChain](https://python.langchain.com/docs/introduction/) | Text splitting and Gemini integration |
| Default vector store | [FAISS](https://github.com/facebookresearch/faiss) | Local similarity search |
| Optional vector store | [Pinecone](https://docs.pinecone.io/) | Managed cloud vector search |
| PDF parsing | [pypdf](https://pypdf.readthedocs.io/) | Extract text from PDF pages |
| DOCX parsing | [python-docx](https://python-docx.readthedocs.io/) | Extract text from Word documents |
| Testing | [pytest](https://docs.pytest.org/) · [Flake8](https://flake8.pycqa.org/) | Backend tests and Python linting |
| Frontend hosting option | [Vercel](https://vercel.com/docs) | Next.js deployment |
| Backend hosting option | [Render](https://render.com/docs) | FastAPI deployment |

### Developer tools

- [Git](https://git-scm.com/doc) and [GitHub](https://docs.github.com/) — source control and collaboration.
- [Visual Studio Code](https://code.visualstudio.com/docs) — recommended editor (optional).
- [Windows PowerShell](https://learn.microsoft.com/powershell/) — commands in the local setup guide.
- [Node.js and npm](https://nodejs.org/en/learn/getting-started/introduction-to-nodejs) — frontend runtime and package manager.
- [Python](https://docs.python.org/3/) — backend runtime.

## 🧠 How it works

Nova AI follows a document-ingestion pipeline and a question-answering pipeline.

### 1. Document ingestion and indexing

1. The user uploads a PDF, TXT, or DOCX file from the Next.js interface.
2. The frontend sends the file to the FastAPI upload endpoint.
3. The backend validates the file and extracts its text.
4. The extracted content is split into smaller, overlapping text chunks.
5. Gemini Embeddings converts each chunk into a numerical vector.
6. The vectors and associated metadata are saved in the configured vector store.
7. The document is marked as indexed and becomes available for retrieval.

### 2. Question answering

1. The user submits a question in the chat interface.
2. The frontend sends the question and workspace identifier to FastAPI.
3. The backend converts the question into an embedding.
4. The vector store retrieves the most relevant document chunks.
5. The context builder filters and limits the retrieved passages.
6. Gemini receives the question together with the selected document context.
7. The response is streamed to the frontend, with source metadata supplied for citation display.

### RAG pipeline

```mermaid
flowchart TD
    A[Upload PDF / TXT / DOCX] --> B[FastAPI upload endpoint]
    B --> C[Validate file and extract text]
    C --> D[Split text into overlapping chunks]
    D --> E[Gemini embedding model]
    E --> F[(FAISS local index)]
    E -. Optional provider .-> G[(Pinecone index)]

    H[User asks a question] --> I[FastAPI RAG endpoint]
    I --> J[Embed question with Gemini]
    J --> K[Vector similarity search]
    F --> K
    G -. Optional provider .-> K
    K --> L[Filter and build context]
    L --> M[Gemini answer generation]
    M --> N[Stream answer + source metadata]
    N --> O[Next.js chat interface]
```

### Key implementation choices

| Component | Current behavior |
|---|---|
| Chunk size | 1,000 characters by default |
| Chunk overlap | 150 characters by default |
| Embedding model | `models/gemini-embedding-001` |
| Answer model | `gemini-2.5-flash` |
| LLM temperature | `0.2` by default |
| Retrieved context | Up to 5 chunks by default |
| Context character limit | 12,000 characters by default |
| Minimum relevance score | `0.30` by default |
| Vector provider | FAISS by default; Pinecone is optional |
| Streaming protocol | Server-Sent Events (`text/event-stream`) |

## 💻 Run locally on Windows

The commands in this section are written for **Windows 10/11 and PowerShell**. The standard local setup runs the frontend and backend in two separate terminal windows.

### 1. Prerequisites

Install the following before starting:

| Requirement | Recommended version | Why it is needed |
|---|---|---|
| [Python](https://www.python.org/downloads/) | 3.11 or newer | FastAPI backend, RAG services, and document processing |
| [Node.js](https://nodejs.org/en/download/) | 20 LTS | Runs the Next.js frontend |
| npm | Included with Node.js | Installs frontend dependencies |
| [Git](https://git-scm.com/downloads) | Current stable release | Clones the repository |
| [Google Gemini API key](https://aistudio.google.com/app/apikey) | Active API key | Required for embeddings and answer generation |
| [PowerShell](https://learn.microsoft.com/powershell/) | Windows PowerShell or PowerShell 7 | Runs the commands below |

The repository CI workflow uses Python 3.11 and Node.js 20. Python 3.11 is therefore the safest baseline for reproducing the automated environment.

Check your installed versions:

```powershell
python --version
node --version
npm --version
git --version
```

You should have Python 3.11+, Node.js 20+, npm, and Git available in the terminal.

### 2. Clone the repository

Choose a folder where you keep development projects. For example, to clone into `D:\PP`:

```powershell
git clone https://github.com/kamakshi232006/Nova-AI.git
```
### 3. Configure the backend

Open a PowerShell terminal at the repository root and create the backend environment file from the example:

```powershell
Copy-Item backend\.env.example backend\.env
notepad backend\.env
```

Add your Google Gemini API key to `backend\.env`:

```dotenv
GEMINI_API_KEY=your_google_gemini_api_key
```

Keep the key private. Do not add it to frontend environment variables, source files, screenshots, or Git commits.

The other settings in `backend\.env.example` have working development defaults. You can keep those defaults for the first local run. See [Configuration reference](#-configuration-reference) for optional tuning.

### 4. Start the backend

Use **Terminal 1** for the backend. From the repository root:

```powershell
Set-Location .\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

When the server starts successfully, keep this terminal open. The backend is now listening at:

- API base URL: `http://127.0.0.1:8000`
- Health check: `http://127.0.0.1:8000/health`
- Interactive Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

The local backend should return a healthy status from the health-check endpoint.

> **PowerShell activation issue:** If PowerShell blocks the virtual-environment activation script, run the following in that terminal and activate the environment again:
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> .\.venv\Scripts\Activate.ps1
> ```
>
> This changes the policy only for the current PowerShell process.

### 5. Configure the frontend

Open **Terminal 2** at the repository root. Copy the frontend environment example:

```powershell
Copy-Item frontend\.env.example frontend\.env.local
notepad frontend\.env.local
```

Set the backend URL to your local FastAPI server:

```dotenv
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

Make sure the value is the local URL, not a previously deployed backend URL. `NEXT_PUBLIC_API_URL` is read by the frontend when it is built or started; restart the frontend after changing it.

### 6. Start the frontend

In Terminal 2:

```powershell
Set-Location .\frontend
npm install
npm run dev
```

Wait for Next.js to report that the development server is ready. Keep this terminal open as well.

Open the application in your browser:

**[http://localhost:3000](http://localhost:3000)**

For voice features, use a supported browser such as Chrome or Edge, grant microphone permission, and access the app through `localhost` or HTTPS.

### 7. Verify the application

Use the following checklist after both services have started:

- [ ] Backend health check responds at `http://127.0.0.1:8000/health`.
- [ ] FastAPI documentation loads at `http://127.0.0.1:8000/docs`.
- [ ] Frontend loads at `http://localhost:3000`.
- [ ] `frontend/.env.local` points to `http://127.0.0.1:8000`.
- [ ] A small, text-based PDF, TXT, or DOCX file uploads successfully.
- [ ] The document can be indexed.
- [ ] A question about the uploaded content returns an answer with source references.
- [ ] A question not supported by the uploaded content is handled as insufficient context.

### Local development: terminal layout

Keep the services running in separate terminals:

| Terminal | Working directory | Command | Local address |
|---|---|---|---|
| Terminal 1 | `backend\` | `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000` | `http://127.0.0.1:8000` |
| Terminal 2 | `frontend\` | `npm run dev` | `http://localhost:3000` |

The normal local setup does **not** require a separate PostgreSQL server or Docker daemon. The backend's document metadata, conversation history, and default FAISS index are file-backed.

With the commands above, Uvicorn is started from the `backend` directory. Therefore, the default relative storage paths resolve under `backend\`:

| Data | Default local path | What it contains |
|---|---|---|
| Temporary uploads | `backend\temp_uploads\` | Short-lived upload files used during extraction; processed temporary files are removed. |
| Document store | `backend\stored_documents\` | JSON files containing extracted document text and metadata. |
| Conversation store | `backend\stored_conversations\` | Per-workspace JSON conversation records. |
| FAISS index | `backend\faiss_index\` | `index.faiss` and `metadata.json` for vector search. |

These are runtime data directories, not source-code folders. Keep user documents and generated index files out of version control, and back up the document store, conversation store, and FAISS index when running a persistent personal deployment.

## ⚙️ Configuration reference

Backend configuration is loaded from `backend/.env`. The values below are read by the backend settings module. Values shown as defaults are the current application defaults.

### Required setting

| Variable | Required | Description |
|---|---:|---|
| `GEMINI_API_KEY` | Yes | Google Gemini API key used by both the embedding and answer-generation providers. |

### Document ingestion and storage

| Variable | Default | Description |
|---|---|---|
| `MAX_UPLOAD_SIZE_MB` | `10` | Maximum accepted size for one upload, in MB. |
| `UPLOAD_DIR` | `temp_uploads` | Temporary location used while processing an upload. |
| `DOCUMENTS_DIR` | `stored_documents` | File-backed document metadata and extracted document storage. |
| `CONVERSATIONS_DIR` | `stored_conversations` | Saved conversation data, separated by workspace identifier. |
| `MAX_USER_PDFS` | `15` | Maximum number of PDFs retained for one workspace. |
| `MAX_USER_CONVERSATIONS` | `15` | Maximum number of saved conversations for one workspace. |

### Embeddings, chunking, and answer generation

| Variable | Default | Description |
|---|---|---|
| `EMBEDDING_MODEL` | `models/gemini-embedding-001` | Gemini model used to embed document chunks and questions. |
| `CHUNK_SIZE` | `1000` | Target chunk size in characters. |
| `CHUNK_OVERLAP` | `150` | Number of overlapping characters between adjacent chunks. |
| `LLM_MODEL` | `gemini-2.5-flash` | Gemini model used to generate answers. |
| `LLM_TEMPERATURE` | `0.2` | Generation temperature. Lower values favor more consistent output. |
| `MAX_CONTEXT_CHUNKS` | `5` | Maximum number of retrieved chunks passed to the context builder. |
| `MAX_CONTEXT_CHARACTERS` | `12000` | Maximum context size in characters. |
| `RAG_MIN_RELEVANCE_SCORE` | `0.30` | Minimum similarity score for a retrieved chunk to be included. |

### Vector store

| Variable | Default | Description |
|---|---|---|
| `VECTOR_STORE_PROVIDER` | `faiss` | Selects `faiss` or `pinecone`. |
| `VECTOR_STORE_DIR` | `faiss_index` | Local FAISS index and metadata directory. |
| `PINECONE_API_KEY` | Empty | API key for the optional Pinecone provider. |
| `PINECONE_INDEX_NAME` | `nexusai-index` | Existing Pinecone index name. |

For the default local setup, keep `VECTOR_STORE_PROVIDER=faiss`. FAISS stores its index and metadata on local disk. To use Pinecone, install its Python SDK in the backend virtual environment (`pip install pinecone`), create a Pinecone index compatible with the selected embedding model, and set the Pinecone variables. Pinecone is not required for local development with FAISS.

### CORS and frontend URL

| Variable | Default / example | Description |
|---|---|---|
| `ALLOWED_ORIGINS` | Includes local frontend origins | Comma-separated frontend origins accepted by the backend CORS configuration. |
| `NEXT_PUBLIC_API_URL` | `http://127.0.0.1:8000` for local development | Frontend API base URL. This belongs in `frontend/.env.local`, not the backend `.env`. |

The backend defaults already include `http://localhost:3000` and `http://127.0.0.1:3000` for local development. For a deployed frontend, add its exact origin to `ALLOWED_ORIGINS`.

### Example optional backend configuration

You can append these values to `backend/.env` when you want to make the defaults explicit:

```dotenv
# File-backed storage
UPLOAD_DIR=temp_uploads
DOCUMENTS_DIR=stored_documents
CONVERSATIONS_DIR=stored_conversations
VECTOR_STORE_DIR=faiss_index

# RAG defaults
EMBEDDING_MODEL=models/gemini-embedding-001
CHUNK_SIZE=1000
CHUNK_OVERLAP=150
LLM_MODEL=gemini-2.5-flash
LLM_TEMPERATURE=0.2
MAX_CONTEXT_CHUNKS=5
MAX_CONTEXT_CHARACTERS=12000
RAG_MIN_RELEVANCE_SCORE=0.30

# Vector provider
VECTOR_STORE_PROVIDER=faiss
```

Do not paste this block over your existing key; keep your actual `GEMINI_API_KEY` value in the same file.

> **API-key integration note:** The backend settings include the legacy `NEXUSAI_API_KEY` name and an `X-API-Key` verification helper. The bundled frontend currently sends `X-User-ID`, but does not send `X-API-Key`. Leave `NEXUSAI_API_KEY` unset for the standard bundled frontend unless you also implement and verify compatible API-key handling.

## 📂 Document processing and workspace limits

| Item | Current behavior |
|---|---|
| Supported extensions | `.pdf`, `.txt`, `.docx` |
| Maximum upload size | 10 MB per file by default |
| PDF capacity | Up to 15 PDFs per workspace |
| PDF replacement | Uploading another PDF at capacity replaces the oldest PDF in that workspace |
| Saved conversations | Up to 15 per workspace |
| Conversation limit behavior | Saving another conversation is rejected until an existing conversation is deleted |
| PDF extraction | Text is extracted page by page using `pypdf` |
| TXT extraction | Reads UTF-8 text, with a Latin-1 fallback |
| DOCX extraction | Extracts non-empty document paragraphs using `python-docx` |
| Indexing | Extracted content is chunked, embedded, and stored in the configured vector store |

### Important extraction details

- Nova AI currently extracts **text**, not image content. Image-only or scanned PDFs may have no extractable text. Run OCR on those PDFs before uploading them.
- DOCX extraction currently reads paragraph text. Table contents are not included in the extracted text at this time.
- Page references are available for PDF extraction. TXT and DOCX content is represented as document-level text rather than physical page-by-page content.
- The maximum upload size and workspace limits are backend configuration values; they can be adjusted for a self-hosted deployment.

## 🔌 API reference

The FastAPI backend exposes the routes below. The `/api/v1` prefix is the recommended API namespace. The application also mounts the same routers without the prefix for compatibility.

Interactive API documentation is available at **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)** when the backend is running locally.

### Health

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` / `HEAD` | `/health` | Backend health check |
| `GET` / `HEAD` | `/api/v1/health` | Versioned health check |

### Document ingestion and management

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/v1/upload` | Upload and extract a PDF, TXT, or DOCX file |
| `GET` | `/api/v1/documents` | List documents for the current workspace |
| `GET` | `/api/v1/documents/{document_id}` | Retrieve one document's metadata |
| `DELETE` | `/api/v1/documents/{document_id}` | Delete a document and its indexed vectors |
| `POST` | `/api/v1/documents/{document_id}/index` | Chunk, embed, and index an uploaded document |

### Search and RAG

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/v1/search` | Run semantic similarity search |
| `POST` | `/api/v1/ask` | Generate a grounded answer with source information |
| `POST` | `/api/v1/ask/stream` | Stream the answer and source metadata using SSE |
| `POST` | `/api/v1/index/rebuild` | Rebuild the FAISS index using the configured embedding model |

### Conversation history and metrics

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/v1/conversations` | List saved conversations |
| `POST` | `/api/v1/conversations` | Save a new conversation |
| `GET` | `/api/v1/conversations/{conversation_id}` | Retrieve a saved conversation |
| `PUT` | `/api/v1/conversations/{conversation_id}` | Update a saved conversation |
| `DELETE` | `/api/v1/conversations/{conversation_id}` | Delete a saved conversation |
| `GET` | `/api/v1/metrics` | Read document and vector-store metrics |

### Workspace identification

The frontend generates a workspace identifier and stores it in browser `localStorage`. Requests include that identifier in the `X-User-ID` header. The backend uses it to associate document and conversation operations with the same browser workspace.

This is workspace separation, not a full user-account or authentication system. Do not expose a public instance to sensitive multi-user workloads without reviewing and strengthening its authentication, authorization, storage, and deployment configuration.

## 🗂️ Project structure

```text
Nova-AI/
│
├── backend/
│   ├── api/                     # Upload, search, RAG, metrics, conversations
│   ├── app/
│   │   └── main.py              # FastAPI application and router registration
│   ├── config/
│   │   └── settings.py          # Environment-based application settings
│   ├── middleware/              # Workspace context and API-key helper
│   ├── models/                  # Pydantic request, response, and domain models
│   ├── services/
│   │   ├── extractor.py         # PDF, TXT, and DOCX text extraction
│   │   ├── chunker.py           # Text chunking
│   │   ├── embedding.py         # Gemini embedding provider
│   │   ├── indexing.py          # Document indexing orchestration
│   │   ├── vector_store.py      # Local FAISS implementation
│   │   ├── vector_store_pinecone.py
│   │   ├── vector_store_factory.py
│   │   ├── context_builder.py   # Retrieval context filtering and formatting
│   │   ├── llm.py               # Gemini answer-generation provider
│   │   └── rag.py               # End-to-end RAG orchestration
│   ├── tests/                   # Backend unit and API tests
│   ├── .env.example             # Backend environment template
│   ├── requirements.txt         # Runtime dependencies
│   └── requirements-dev.txt     # Test and lint dependencies
│
├── frontend/
│   ├── app/                     # Next.js App Router pages
│   ├── components/              # UI, chat, document, and layout components
│   ├── lib/
│   │   └── api.ts               # Frontend API client
│   ├── public/                  # Static assets and README banner
│   ├── types/                   # Shared TypeScript types
│   ├── package.json             # Frontend scripts and dependencies
│   └── .env.example             # Frontend environment template
│
├── docs/
│   └── ARCHITECTURE.md          # Detailed system architecture
│
├── .github/
│   └── workflows/
│       └── ci.yml               # GitHub Actions CI pipeline
│
├── LICENSE
├── SECURITY.md
├── PROJECT_STATE.md
└── README.md
```

## 🧪 Testing and quality checks

### Backend tests

The development requirements include `pytest` and `flake8`. From the repository root:

```powershell
Set-Location .\backend
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pytest -v
```

Run the Python style checks:

```powershell
flake8 . --max-line-length=88 --extend-ignore=E203
```

### Frontend checks

From the repository root:

```powershell
Set-Location .\frontend
npm install
npm run lint
npm run build
```

`npm run build` creates the optimized Next.js production build. `npm run lint` runs the lint command configured in `frontend/package.json`.

### Continuous integration

The repository includes a GitHub Actions workflow at `.github/workflows/ci.yml`. It runs on pushes and pull requests targeting `main` and `develop`, and includes frontend linting, backend linting, and backend tests.

## ☁️ Deploy your own instance

Nova AI can be deployed as two services:

- **Frontend:** Next.js application hosted on a platform such as [Vercel](https://vercel.com/docs).
- **Backend:** FastAPI application hosted on a persistent service such as [Render](https://render.com/docs).

The repository includes deployment configuration examples in `render.yaml`, `vercel.json`, and `frontend/vercel.json`.

### 1. Deploy the backend

Configure the backend service with:

| Setting | Value |
|---|---|
| Root directory | `backend` |
| Runtime | Python |
| Build command | `pip install -r requirements.txt` |
| Start command | `uvicorn app.main:app --host 0.0.0.0 --port $PORT` |
| Secret environment variable | `GEMINI_API_KEY` |

Also configure:

- `ALLOWED_ORIGINS` with the exact production frontend origin(s), separated by commas.
- `DOCUMENTS_DIR`, `CONVERSATIONS_DIR`, and `VECTOR_STORE_DIR` to directories on persistent storage.
- `UPLOAD_DIR` for temporary upload processing.
- `VECTOR_STORE_PROVIDER=faiss` when using the local FAISS index.

### 2. Configure persistent storage

The default document store, conversation store, and FAISS vector index are file-backed. On a hosting provider with ephemeral filesystems, these files may be lost when the service restarts or is redeployed.

Attach a persistent disk or persistent volume and point the storage variables to locations on that disk. Keep the following data on persistent storage:

- `DOCUMENTS_DIR`
- `CONVERSATIONS_DIR`
- `VECTOR_STORE_DIR`

`UPLOAD_DIR` is used for temporary file processing and does not normally need long-term persistence.

### 3. Deploy the frontend

Deploy the `frontend/` directory as a Next.js application and set:

```dotenv
NEXT_PUBLIC_API_URL=https://your-backend-domain.example
```

This is a public frontend environment variable and is embedded into the frontend build. Set it before building and redeploy the frontend whenever the backend URL changes.

### 4. Configure production security and verify

1. Store `GEMINI_API_KEY` in the hosting provider's secret manager.
2. Do not commit `.env`, `.env.local`, API keys, or private documents.
3. Configure `ALLOWED_ORIGINS` with the exact frontend origin.
4. Enable HTTPS for the frontend and backend.
5. Verify the backend `/health` endpoint.
6. Upload a test document, index it, and ask a question whose answer is present in that document.
7. Confirm that the answer includes the expected source information.
8. Confirm that uploaded documents, conversations, and the vector index survive a service restart.

### Optional: use Pinecone

To use Pinecone instead of the local FAISS index:

1. Install the Pinecone SDK in the backend environment: `pip install pinecone`.
2. Create a Pinecone index compatible with the selected Gemini embedding model's vector dimension and similarity configuration.
3. Set `VECTOR_STORE_PROVIDER=pinecone`.
4. Set `PINECONE_API_KEY` and `PINECONE_INDEX_NAME`.
5. Deploy/restart the backend and verify document indexing and retrieval.

The automatic **Rebuild index** endpoint is supported for FAISS. If the embedding model changes, the Pinecone index must be recreated with the new embedding dimension before indexing with that model.

## 🛠️ Troubleshooting

| Problem | Likely cause | What to check |
|---|---|---|
| `GEMINI_API_KEY is not configured` | Backend environment file is missing the key or was loaded from the wrong working directory | Confirm the key is in `backend/.env`; start Uvicorn from the `backend` directory and restart it after editing `.env`. |
| Frontend cannot reach the API | Incorrect frontend API URL or backend is not running | Check `frontend/.env.local`, confirm the backend is listening on port `8000`, and restart Next.js after changing the URL. |
| CORS error in browser | Frontend origin is not allowed by backend | Confirm the origin includes the correct protocol, hostname, and port in `ALLOWED_ORIGINS`. |
| PowerShell refuses to activate `.venv` | Script execution policy blocks activation | Use the process-scoped execution-policy command in the backend setup section. |
| PDF uploads but indexing fails | PDF may be scanned/image-only, corrupted, or contain no extractable text | Try a text-searchable PDF or OCR the scanned PDF before upload. |
| Answer says context is insufficient | The document may not be indexed, or relevant passages may be below the relevance threshold | Check the document status, index it, and verify that the question is supported by the uploaded text. |
| FAISS embedding-dimension error | The embedding model changed but the existing index uses the previous vector dimension | Use **Rebuild index** in the application to re-embed documents already in the FAISS index. |
| Pinecone connection fails | Incorrect API key, index name, or index configuration | Verify Pinecone credentials, index name, vector dimension, and that the Pinecone SDK is installed. |
| Port `8000` or `3000` is already in use | Another process is using the development port | Stop the other process or configure a different port and update `NEXT_PUBLIC_API_URL` accordingly. |
| Saved workspace appears empty in another browser | Workspace IDs are stored per browser profile and site origin | Reopen the same browser profile and the same site origin used previously. |

### Rebuilding the FAISS index

When changing the embedding model, existing vectors may no longer match the new model's output dimension. Use the application's **Rebuild index** action for FAISS. It re-embeds documents already represented in the index; uploaded documents that have not yet been indexed are preserved for later indexing.

For Pinecone, create a replacement index with a dimension compatible with the new embedding model before switching over.

## 🔐 Security notes

- Keep Gemini and Pinecone credentials on the backend only.
- Never commit `.env`, `.env.local`, API keys, or user-uploaded documents.
- Treat `NEXT_PUBLIC_*` variables as public; never place secrets in them.
- Use HTTPS for deployed frontend and backend services.
- Configure CORS with trusted frontend origins rather than permissive production origins.
- The current browser workspace identifier is not a substitute for user authentication. Add proper authentication and authorization before using the project for sensitive or regulated multi-user data.
- Review storage access, retention, backups, and deletion behavior before deploying with real private documents.
- Report security issues privately in accordance with [SECURITY.md](SECURITY.md), rather than publishing sensitive exploit details in a public issue.

## 📄 Further documentation

- [System architecture](docs/ARCHITECTURE.md) — detailed architecture, ingestion, RAG, workspace, and deployment diagrams.
- [Project state](PROJECT_STATE.md) — implementation phases and project milestones.
- [Frontend improvement notes](FRONTEND_IMPROVEMENTS.md) — frontend development notes.
- [Security policy](SECURITY.md) — responsible vulnerability disclosure guidance.
- [Release notes](release-notes.md) — project release notes.
- [License](LICENSE) — licensing terms.

## 📜 License

This project is distributed under the license in the [`LICENSE`](LICENSE) file. Review that file before copying, modifying, or redistributing the project.

---

<div align="center">

**Built with curiosity, documentation, and a little help from AI.**

[⬆ Back to top](#-nova-ai)

</div>
