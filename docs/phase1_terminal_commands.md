# NyayaMitra Phase 1 Terminal Commands

## Frontend setup (React 18 + TypeScript + Vite + Tailwind + Zustand + Capacitor 5)

```powershell
# from repository root
cd frontend
npm create vite@latest . -- --template react-ts
npm install

# Tailwind
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p

# State management
npm install zustand

# Mobile wrapper (Capacitor 5)
npm install @capacitor/core@5 @capacitor/cli@5
npx cap init NyayaMitra com.nyayamitra.app

# Optional for shadcn/ui (run after Tailwind is configured)
npx shadcn@latest init
```

## Backend setup (FastAPI + SQLAlchemy)

```powershell
# from repository root
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Ingestion script usage

```powershell
# from repository root
python scripts/ingest_statutes.py --input-dir .\data\statutes --dry-run
python scripts/ingest_statutes.py --input-dir .\data\statutes --collection indian_statutes
```
