# Manus Agent Stack

Ein kollektiver Multi-Agenten-Superintelligenz-Stack für vollumfängliche Unternehmensanalysen, Finanzmodelle und Geschäftsentwicklung.

## Übersicht

Manus ist ein hochspezialisiertes Expertensystem bestehend aus 8 koordinierten Agenten:

1. **Markt- & Wettbewerbsanalyse-Agent** - TAM/SAM/SOM, Trends, Porter's Five Forces
2. **Finanzmodell-Generator** - 3-Statement-Modelle, Szenarien, Sensitivitäten
3. **Rechtliche Due-Diligence-Analyse** - IP, HR, Datenschutz, Risikoprofile
4. **Dossier-Compiler** - 260-seitige Unternehmensdossiers
5. **ESG/SDG-Impact & Maslow-Mapping-Agent** - Nachhaltigkeitsanalysen
6. **Quellen-Verifikations- & Zitations-Agent** - Evidenzbasierte Quellenprüfung
7. **UI-Optimierungs-Agent** - UX-Analysen und A/B-Test-Strategien
8. **Ideen-Generator-Agent** - 100.000 Geschäftsideen täglich

## Technologie-Stack

- **Frontend**: React/TypeScript (Lovable Integration)
- **Backend**: Python/FastAPI
- **Datenbank**: Supabase (PostgreSQL)
- **Deployment**: Vercel/Railway
- **Versionskontrolle**: GitHub
- **AI/ML**: OpenAI GPT-4, Custom Models

## Projektstruktur

```
manus-agent-stack/
├── frontend/           # React Frontend (Lovable)
├── backend/           # Python FastAPI Backend
├── agents/            # Spezialisierte Agent-Module
├── database/          # Supabase Schema & Migrations
├── docs/              # Dokumentation
├── tests/             # Test-Suites
└── deployment/        # Deployment-Konfigurationen
```

## Installation

```bash
# Repository klonen
git clone https://github.com/fabian-klees/manus-agent-stack.git
cd manus-agent-stack

# Backend Setup
cd backend
pip install -r requirements.txt

# Frontend Setup
cd ../frontend
npm install

# Umgebungsvariablen konfigurieren
cp .env.example .env
```

## Entwicklung

```bash
# Backend starten
cd backend
uvicorn main:app --reload

# Frontend starten
cd frontend
npm run dev
```

## Deployment

Das Projekt ist für nahtlose Integration mit Lovable, Supabase und automatisches GitHub-Deployment konfiguriert.

## Lizenz

MIT License
