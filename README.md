# Python with GenAI & Agentic AI

A progressive collection of backend and AI-powered projects built with **Python**, **FastAPI**, **SQLModel / SQLite**, **MongoDB**, **Qdrant**, **LangChain**, and **Google Gemini**. The repository starts with FastAPI fundamentals and builds up to Retrieval-Augmented Generation (RAG), AI document analysis, concurrent travel aggregation with Server-Sent Events (SSE), and multimodal crop disease vision.

---

## Projects Overview

| # | Project | Description | Key Stack |
|---|---------|-------------|-----------|
| 00 | [`fast-api-foundation`](./fast-api-foundation) | Foundational FastAPI setup, routing, OpenAPI metadata, and request inspection | FastAPI, Uvicorn |
| 01 | [`01-chai-menu`](./01-chai-menu) | Read-only Chai Point menu API with category filtering and item lookup | FastAPI, Pydantic |
| 02 | [`02-pincode-lookup`](./02-pincode-lookup) | Indian pincode lookup & bulk validation API with custom exception handlers | FastAPI, Pydantic Validators |
| 03 | [`03_rangmanch`](./03_rangmanch) | Play review CRUD API with pagination and average rating aggregation | FastAPI, SQLModel, SQLite |
| 04 | [`04_dabbewala`](./04_dabbewala) | Delivery order management and daily order statistics API | FastAPI, SQLModel, SQLite |
| 05 | [`05-kitab-exchange`](./05-kitab-exchange) | Used book exchange platform API with header-based API key authentication | FastAPI, SQLModel, SQLite |
| 06 | [`06-rag`](./06-rag) | PDF Retrieval-Augmented Generation (RAG) API with vector indexing & Q&A | FastAPI, LangChain, Qdrant, Gemini |
| 07 | [`07-vakeel-api`](./07-vakeel-api) | AI-powered contract upload, parsing, and clause/risk analysis API | FastAPI, MongoDB, PyPDF2, Gemini |
| 08 | [`08-yatra-app`](./08-yatra-app) | Travel planner aggregating weather, places, and currency with SSE streaming | FastAPI, `httpx`, `asyncio`, SSE |
| 09 | [`09-netra-vision`](./09-netra-vision) | Multimodal crop disease detection and treatment recommendation API | FastAPI, Pillow, Gemini Vision |

---

## Project Details

### 00. FastAPI Foundation (`fast-api-foundation/`)
A starter FastAPI project demonstrating core framework concepts:
- Configuring OpenAPI metadata (`docs_url`, `redoc_url`, `openapi_url`), route tags, summaries, and descriptions (`01_fastapi_foundation.py`).
- Inspecting raw HTTP requests (`method`, `url`, `headers`, `path_params`, `query_params`) via `fastapi.Request`.
- Minimal app entrypoint (`main.py`).

### 01. Chai Point Menu API (`01-chai-menu/`)
A read-only menu API designed for kiosk displays and mobile apps:
- **Models**: `MenuItem` and `MenuResponse` using Pydantic.
- **Endpoints**:
  - `GET /` — Health check
  - `GET /menu` — List all items, with optional `?category=` filtering (`chai`, `snacks`, `combo`)
  - `GET /menu/{item_id}` — Fetch a single menu item by ID (returns `404` if not found)

### 02. Pincode Lookup API (`02-pincode-lookup/`)
An Indian pincode lookup service for auto-filling city, state, and district at checkout:
- **Validation**: Pydantic `@field_validator` rules enforcing 6-digit numeric pincodes and bulk request limits (1–20 pincodes).
- **Custom Error Handling**: `PincodeNotFoundError` and `InvalidPincodeError` registered with FastAPI exception handlers.
- **Endpoints**:
  - `GET /health` — Health check
  - `GET /pincode/{code}` — Lookup a single 6-digit pincode
  - `POST /pincode/bulk` — Batch lookup returning `found`, `not_found`, `results`, and `missing` lists

### 03. Rangmanch Review API (`03_rangmanch/`)
A full CRUD API for theatre/play reviews backed by SQLite:
- **Database**: SQLite (`rangmanch.db`) managed with SQLModel and FastAPI `lifespan` startup table creation.
- **Endpoints (`/review`)**:
  - `POST /review/` — Create a new review
  - `GET /review/` — List reviews with optional `play_name` filter and `skip`/`limit` pagination
  - `GET /review/average/{play_name}` — Compute average rating and total review count for a play
  - `GET /review/{review_id}` — Get a review by ID
  - `PATCH /review/{review_id}` — Partially update a review
  - `DELETE /review/{review_id}` — Delete a review

### 04. Dabbewala API (`04_dabbewala/`)
An order management and reporting API for dabbewala deliveries:
- **Database**: SQLite (`dabbewala.db`) with SQLModel.
- **Endpoints**:
  - `POST /orders/` — Create a delivery order
  - `GET /orders/` — List orders with optional `status`, `created_date`, and pagination (`skip`, `limit`)
  - `GET /stats/daily` — Daily summary of order counts grouped by `OrderStatus` for a given UTC date

### 05. Kitaab Exchange API (`05-kitab-exchange/`)
A used-book exchange API with user management, book listings, and API key protection:
- **Database**: SQLite (`kitab.db`) with SQLModel (`User` and `Book` models).
- **Authentication**: Protected write routes requiring an `x-api-key` header (`auth.py`).
- **Endpoints**:
  - `POST /users/` (protected), `GET /users/` — Register and list users
  - `GET /books/` — List unsold books with optional `title` and `author` filters
  - `POST /books/` (protected) — Add a book listing
  - `PATCH /books/{book_id}` (protected) — Update book details
  - `PATCH /books/{book_id}/sold` (protected) — Mark a book as sold

### 06. RAG API (`06-rag/`)
A Retrieval-Augmented Generation (RAG) pipeline for querying PDF documents:
- **Infrastructure**: Qdrant vector database via `docker-compose.yml` (`localhost:6333`).
- **Indexing (`app/index.py`)**: Loads `app/data/sample.pdf` with `PyPDFLoader`, splits text with `RecursiveCharacterTextSplitter`, generates embeddings using `gemini-embedding-001`, and upserts batches into Qdrant (`rag_gemini` collection) with deterministic UUID5 IDs and rate-limit retry handling. (`app/delete_collection.py` is also provided for cleanup.)
- **Querying (`POST /query/`)**: Performs similarity search in Qdrant and sends the retrieved page-annotated context to `gemini-3.5-flash-lite` via `langchain-google-genai`.

### 07. Vakeel Contract API (`07-vakeel-api/`)
An AI-powered legal contract analyzer using MongoDB and Google Gemini:
- **Infrastructure**: MongoDB via `docker-compose.yml` (`localhost:27017`).
- **Services**: Extracts text from uploaded `.pdf` and `.txt` files (`PyPDF2`), then sends contract text to `gemini-3.5-flash` (`google-genai` Interactions API) to return structured summaries, contract type, key clauses, risk flags, overall risk level, and recommendations.
- **Endpoints**:
  - `POST /contracts/upload` — Upload and parse a contract
  - `GET /contracts/` & `GET /contracts/{contract_id}` — List or retrieve uploaded contracts
  - `POST /analysis/analyse/{contract_id}` — Run Gemini contract analysis and store results
  - `GET /analysis/`, `GET /analysis/{analysis_id}`, `GET /analysis/contract/{contract_id}` — Retrieve saved analyses

### 08. Yatra Planner API (`08-yatra-app/`)
An asynchronous travel planning API that aggregates multiple data sources:
- **Services**:
  - Weather forecasts via `httpx` (`weatherapi.com`) with 1-hour in-memory TTL caching
  - Currency conversion rates via `httpx` (`exchangerate-api.com`) with 1-hour in-memory TTL caching
  - Curated points of interest for Indian destinations (`goa`, `jaipur`, `rishikesh`, `manali`)
- **Endpoints**:
  - `POST /plan/` — Validates trip dates (1–14 days) and fetches weather, places, and currency rates concurrently using `asyncio.gather`
  - `POST /stream/plan` — Streams step-by-step aggregation progress and results in real time using **Server-Sent Events (SSE)** (`text/event-stream`)

### 09. Netra Vision AI (`09-netra-vision/`)
An AI-powered crop disease detection API built with Gemini Vision:
- **Image Processing (`app/services/image.py`)**: Validates JPEG/PNG uploads (up to 15 MB), resizes oversized images above `2048px` using Pillow, and saves processed images to `uploads/`.
- **Vision Analysis (`app/services/vision.py`)**: Uses `gemini-3.5-flash` (`google-genai` Interactions API) with base64-encoded images to return structured JSON containing `crop_detected`, `severity`, `diseases` (with confidence & symptoms), `treatments` (organic/chemical/preventive with urgency), and `overall_health`.
- **Endpoints**:
  - `POST /analyse/` — Analyse a single crop/plant image
  - `POST /analyse/batch` — Upload and analyse multiple images in one request

---

## Getting Started

### Prerequisites
- **Python 3.10+**
- **Docker & Docker Compose** (required for `06-rag` Qdrant and `07-vakeel-api` MongoDB)
- **Google Gemini API Key** (required for `06-rag`, `07-vakeel-api`, and `09-netra-vision`)

### Running a Project

1. **Navigate into a project directory** (each project maintains its own `requirements.txt`):
   ```bash
   cd 03_rangmanch
   ```

2. **Create and activate a virtual environment, then install dependencies**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Start backing services** (if applicable):
   - For `06-rag` or `07-vakeel-api`:
     ```bash
     docker compose up -d
     ```
   - Configure required environment variables in a `.env` file inside the project directory (e.g., `GOOGLE_API_KEY` for `06-rag`, `GEMINI_API_KEY` / `MONGODB_URI` for `07-vakeel-api`, `GEMINI_API_KEY` for `09-netra-vision`).

4. **Start the FastAPI server**:
   - For projects with `main.py` at the project root (`fast-api-foundation`, `01`–`05`):
     ```bash
     uvicorn main:app --reload
     ```
   - For projects with `app/main.py` (`06`–`09`):
     ```bash
     uvicorn app.main:app --reload
     ```

5. **Explore the interactive API docs**:
   Open `http://127.0.0.1:8000/docs` (Swagger UI) or `http://127.0.0.1:8000/redoc` in your browser.
