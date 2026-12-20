# Nova AI

Nova AI is a personal document knowledge workspace. Upload PDF, TXT, or DOCX files, then ask questions and receive answers grounded in indexed document content with source citations.

## Features

- Document upload, indexing, and management
- Saved chat history with up to 15 resumable conversations per browser workspace (no cross-device sign-in; use the same browser and site address)
- Up to 15 PDFs per workspace; a new PDF replaces the oldest PDF
- Retrieval-augmented chat with streamed answers and source citations
- FAISS vector search by default, with optional Pinecone configuration
- Hands-free voice conversations with speech input and selectable male/female spoken answers (Chrome/Edge; HTTPS or localhost)
- Light and dark themes
- Client-side chat PDF export

## Technology

- **Frontend:** Next.js, React, TypeScript, Tailwind CSS
- **Backend:** FastAPI and Python
- **AI:** Google Gemini for embeddings and answer generation
- **Vector search:** FAISS by default; Pinecone is optional

## Run locally

### Requirements

- Python 3.11 or newer
- Node.js and npm
- A Google Gemini API key

### Backend

From the repository root, create a backend environment file:

```powershell
Copy-Item backend\.env.example backend\.env
```

Set `GEMINI_API_KEY` in `backend\.env`, then install and run the API:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The API health check is available at `http://127.0.0.1:8000/health`.

### Frontend

In another terminal, create `frontend\.env.local` with the local backend URL:

```dotenv
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

Then start the frontend:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

## Deploy your own instance

Deploy the backend and frontend as separate services, or use another hosting setup that supports Next.js and a persistent FastAPI service.

1. Create a Gemini API key and configure it as the backend `GEMINI_API_KEY` environment variable. Keep secrets in the hosting provider's secret manager; do not put them in frontend variables or commit them.
2. Deploy the backend using Python 3.11+, installing `backend/requirements.txt` and starting it with:

   ```text
   uvicorn app.main:app --host 0.0.0.0 --port $PORT
   ```

3. Configure the backend `ALLOWED_ORIGINS` with the exact deployed frontend origin(s), comma-separated.
4. Configure `DOCUMENTS_DIR`, `CONVERSATIONS_DIR`, `VECTOR_STORE_DIR`, and `UPLOAD_DIR` on persistent storage. The default FAISS store, saved conversations, and uploaded documents are local files and will not survive ephemeral deployments without a persistent disk.
5. Deploy `frontend/` as a Next.js application and set `NEXT_PUBLIC_API_URL` to the public backend base URL. This value is included in the frontend build, so set it before building or redeploy after changing it.
6. Enable HTTPS for the public frontend and backend, then verify the backend `/health` endpoint, document upload, indexing, and a grounded chat query.

The backend also supports `NOVAAI_API_KEY`. If set, API requests must include the matching `X-API-Key` header. The frontend client does not currently send this header, so do not enable this setting for the current frontend unless you also add compatible client-side authentication.

For Pinecone instead of local FAISS, configure `VECTOR_STORE_PROVIDER=pinecone`, `PINECONE_API_KEY`, and `PINECONE_INDEX_NAME` on the backend.

If a model change causes an embedding-dimension error with FAISS, use **Rebuild index** in the chat error message. This re-embeds documents already in the shared index and preserves uploaded documents that have not been indexed. Pinecone indices must be recreated with the new embedding dimension before they can be used.

## Project layout

```text
backend/     FastAPI application, RAG services, and tests
frontend/    Next.js application
docs/        Architecture and design notes
```

## Checks

Build the frontend:

```powershell
cd frontend
npm run build
```

Run backend tests:

```powershell
cd backend
pytest
```

## License

See [LICENSE](LICENSE).
