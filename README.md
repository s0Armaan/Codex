# Academic OS — Feature 1 Foundation

Production-style scaffold for a local AI-powered academic system with modular architecture.

## Folder structure

```text
backend/      # FastAPI app, API routes, services, models, logging
frontend/     # Next.js + Tailwind + Framer Motion UI
database/     # SQL schema bootstrap
services/     # Reserved for future service modules
ai/           # Reserved for future AI provider adapters/prompts
```

## Implemented feature: Study Automation

1. Upload lecture PDF via `POST /api/study/upload`.
2. Trigger async processing via `POST /api/study/{lecture_id}/process`.
3. Backend parses PDF page-by-page using `pdfplumber`.
4. AI abstraction service generates:
   - subtopic summary
   - key formulas
   - key definitions
   - clean explanation
   - multi-difficulty practice questions
5. Results are stored in PostgreSQL tables:
   - `uploaded_lectures`
   - `slide_summaries`
   - `practice_questions`
6. Frontend page `/study-automation` displays structured cards and LaTeX formulas.

## Run locally (simple)

1. Copy env file:
   ```bash
   cp .env.example .env
   ```
2. (Optional but recommended) add your OpenAI key in `.env`:
   ```env
   OPENAI_API_KEY=sk-...
   ```
   If you leave it empty, the app still works with safe fallback summaries.
3. Start everything:
   ```bash
   docker compose up --build
   ```
4. Open:
   - Frontend: http://localhost:3000
   - Backend docs: http://localhost:8000/docs

## Notes for non-coders

- If upload works but summaries look generic, add `OPENAI_API_KEY` in `.env` and restart.
- If Docker is not installed, install Docker Desktop first.
- If port conflicts happen, close other apps using ports `3000`, `5432`, or `8000`.
