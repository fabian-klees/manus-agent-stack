'''
# Manus Agent Stack

**Kollektiver Multi-Agenten-Superintelligenz-Stack für vollumfängliche Unternehmensanalysen**

---

## Inhaltsverzeichnis

- [Projektübersicht](#projektübersicht)
- [Features](#features)
- [Architektur](#architektur)
- [Technologie-Stack](#technologie-stack)
- [Erste Schritte](#erste-schritte)
  - [Voraussetzungen](#voraussetzungen)
  - [Installation](#installation)
- [Nutzung](#nutzung)
  - [Backend starten](#backend-starten)
  - [Frontend starten](#frontend-starten)
- [Integrationen](#integrationen)
  - [Supabase](#supabase)
  - [Lovable](#lovable)
  - [GitHub](#github)
- [Projektstruktur](#projektstruktur)
- [Mitwirken](#mitwirken)
- [Lizenz](#lizenz)

---

## Projektübersicht

Der Manus Agent Stack ist ein fortschrittliches System, das acht spezialisierte KI-Agenten kombiniert, um tiefgehende und umfassende Unternehmensanalysen durchzuführen. Jeder Agent ist auf einen bestimmten Bereich der Geschäftsanalyse spezialisiert, von der Marktanalyse bis zur UI-Optimierung. Das System ist darauf ausgelegt, in Echtzeit Daten zu verarbeiten, Analysen zu generieren und die Ergebnisse in einem übersichtlichen Dashboard zu präsentieren.

## Features

- **Multi-Agenten-System**: Acht spezialisierte Agenten für eine 360-Grad-Analyse.
- **Modernes Frontend**: Ein interaktives Dashboard, das mit React und Shadcn/UI erstellt wurde, um Analysedaten zu visualisieren.
- **Skalierbares Backend**: Eine robuste API auf Basis von FastAPI, die die Agenten orchestriert und Daten verarbeitet.
- **Datenbank-Integration**: Vollständige Integration mit Supabase für Datenpersistenz, Authentifizierung und Echtzeit-Updates.
- **CI/CD-Pipeline**: Automatisierte Test- und Deployment-Workflows mit GitHub Actions.
- **Lovable-Integration**: Anbindung an die Lovable-Plattform für Echtzeit-Monitoring und -Updates.

## Architektur

Die Architektur des Manus Agent Stacks ist in drei Hauptkomponenten unterteilt:

1.  **Frontend**: Eine React-Anwendung, die als Benutzeroberfläche für die Interaktion mit dem System dient. Sie zeigt den Status der Agenten, die Analyseergebnisse und ermöglicht die Initiierung neuer Analysen.
2.  **Backend**: Ein FastAPI-Server, der als zentraler Orchestrator für die Agenten fungiert. Er empfängt Anfragen vom Frontend, startet die entsprechenden Agentenprozesse und speichert die Ergebnisse in der Supabase-Datenbank.
3.  **Agenten**: Eine Sammlung von Python-Skripten, die jeweils eine spezifische Analyseaufgabe ausführen. Die Agenten arbeiten unabhängig voneinander und können parallel ausgeführt werden.

## Technologie-Stack

- **Frontend**: React, Vite, Tailwind CSS, Shadcn/UI
- **Backend**: Python, FastAPI, Uvicorn
- **Datenbank**: Supabase (PostgreSQL)
- **CI/CD**: GitHub Actions
- **Integrationen**: Lovable, OpenAI

## Erste Schritte

### Voraussetzungen

- Node.js (v18 oder höher)
- Python (v3.11 oder höher)
- pnpm
- Ein Supabase-Konto
- Ein Lovable-Konto
- Ein OpenAI-API-Schlüssel

### Installation

1.  **Repository klonen**:

    ```bash
    gh repo clone <your-github-username>/manus-agent-stack
    cd manus-agent-stack
    ```

2.  **Umgebungsvariablen einrichten**:

    Kopieren Sie die `.env.example`-Datei zu `.env` und füllen Sie die erforderlichen Werte für Supabase, OpenAI, Lovable und GitHub aus.

    ```bash
    cp .env.example .env
    ```

3.  **Backend-Abhängigkeiten installieren**:

    ```bash
    cd backend
    pip install -r requirements.txt
    ```

4.  **Frontend-Abhängigkeiten installieren**:

    ```bash
    cd ../frontend/manus-dashboard
    pnpm install
    ```

## Nutzung

### Backend starten

```bash
cd backend
uvicorn main:app --reload
```

Das Backend ist nun unter `http://localhost:8000` erreichbar.

### Frontend starten

```bash
cd frontend/manus-dashboard
pnpm run dev
```

Das Frontend ist nun unter `http://localhost:5173` erreichbar.

## Integrationen

### Supabase

Die Supabase-Integration wird für die Authentifizierung, die Datenspeicherung und für Echtzeit-Updates verwendet. Das Datenbankschema befindet sich in `database/schema.sql`. Um das Schema in Ihrem Supabase-Projekt zu installieren, führen Sie den SQL-Code im Supabase SQL Editor aus.

### Lovable

Die Lovable-Integration ermöglicht Echtzeit-Monitoring und -Updates. Der `useLovableIntegration`-Hook im Frontend stellt die Verbindung zur Lovable-Plattform her.

### GitHub

Das Projekt ist vollständig in GitHub integriert, einschließlich einer CI/CD-Pipeline mit GitHub Actions, die bei jedem Push in das `main`- oder `develop`-Branch ausgeführt wird.

## Projektstruktur

```
manus-agent-stack/
├── .github/                # GitHub Actions Workflows
│   └── workflows/
│       └── ci-cd.yml
├── agents/                 # Spezialisierte Agenten-Module
├── backend/                # FastAPI Backend
│   ├── agents/             # Kopie der Agenten-Module für das Backend
│   ├── tests/              # Backend-Tests
│   ├── main.py             # Haupt-API-Anwendung
│   ├── requirements.txt    # Python-Abhängigkeiten
│   └── supabase_client.py  # Supabase-Client
├── database/               # Datenbank-Schema
│   └── schema.sql
├── docs/                   # Dokumentation
│   └── README.md
├── frontend/               # React Frontend
│   └── manus-dashboard/
│       ├── public/
│       ├── src/              # Frontend-Source-Code
│       │   ├── components/   # React-Komponenten
│       │   ├── hooks/        # React-Hooks für Integrationen
│       │   ├── App.jsx       # Haupt-App-Komponente
│       │   └── App.test.js   # Frontend-Tests
│       ├── package.json      # Node.js-Abhängigkeiten
│       └── vite.config.js    # Vite-Konfiguration
├── .env.example            # Vorlage für Umgebungsvariablen
└── README.md               # Haupt-README
```

## Mitwirken

Beiträge sind willkommen! Bitte lesen Sie die `CONTRIBUTING.md` für weitere Informationen.

## Lizenz

Dieses Projekt ist unter der MIT-Lizenz lizenziert. Siehe die `LICENSE`-Datei für weitere Details.
'''
