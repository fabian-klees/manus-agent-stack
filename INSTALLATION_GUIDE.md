# 🚀 Manus Agent Stack - Komplette Installationsanleitung

**Eine Schritt-für-Schritt-Anleitung für Nicht-Entwickler**

---

## 📋 Was Sie benötigen

Bevor wir beginnen, müssen Sie sich bei folgenden Diensten registrieren (alle kostenlos verfügbar):

1. **GitHub-Konto** - Für den Code
2. **Supabase-Konto** - Für die Datenbank
3. **Lovable-Konto** - Für die Integration
4. **OpenAI-Konto** - Für die KI-Funktionen
5. **Vercel-Konto** - Für das Hosting (optional, aber empfohlen)

---

## 🎯 Schritt 1: Konten erstellen

### GitHub-Konto erstellen
1. Gehen Sie zu [github.com](https://github.com)
2. Klicken Sie auf "Sign up"
3. Erstellen Sie ein kostenloses Konto
4. Bestätigen Sie Ihre E-Mail-Adresse

### Supabase-Konto erstellen
1. Gehen Sie zu [supabase.com](https://supabase.com)
2. Klicken Sie auf "Start your project"
3. Melden Sie sich mit GitHub an
4. Erstellen Sie ein neues Projekt:
   - **Name**: `manus-agent-stack`
   - **Database Password**: Wählen Sie ein sicheres Passwort
   - **Region**: Europe (West) - für bessere Performance in Deutschland

### OpenAI-Konto erstellen
1. Gehen Sie zu [platform.openai.com](https://platform.openai.com)
2. Erstellen Sie ein Konto
3. Gehen Sie zu "API Keys"
4. Erstellen Sie einen neuen API-Schlüssel
5. **WICHTIG**: Kopieren Sie den Schlüssel sofort - er wird nur einmal angezeigt!

### Lovable-Konto erstellen
1. Gehen Sie zu [lovable.dev](https://lovable.dev)
2. Erstellen Sie ein Konto
3. Erstellen Sie ein neues Projekt
4. Notieren Sie sich die Projekt-ID

---

## 🔧 Schritt 2: Supabase-Datenbank einrichten

1. **Öffnen Sie Ihr Supabase-Projekt**
2. **Gehen Sie zum SQL Editor** (linke Seitenleiste)
3. **Kopieren Sie den folgenden Code** und fügen Sie ihn ein:

```sql
-- Manus Agent Stack Database Schema
-- Supabase PostgreSQL Schema

-- Enable necessary extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Companies table
CREATE TABLE companies (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    industry VARCHAR(100),
    description TEXT,
    website VARCHAR(255),
    size_category VARCHAR(50),
    founded_year INTEGER,
    headquarters VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Analysis sessions table
CREATE TABLE analysis_sessions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES companies(id) ON DELETE CASCADE,
    session_name VARCHAR(255),
    status VARCHAR(50) DEFAULT 'pending',
    started_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    completed_at TIMESTAMP WITH TIME ZONE,
    total_progress INTEGER DEFAULT 0,
    dossier_pages INTEGER DEFAULT 0,
    ideas_generated INTEGER DEFAULT 0,
    created_by UUID,
    metadata JSONB DEFAULT '{}'::jsonb
);

-- Agent executions table
CREATE TABLE agent_executions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    session_id UUID REFERENCES analysis_sessions(id) ON DELETE CASCADE,
    agent_type VARCHAR(100) NOT NULL,
    agent_name VARCHAR(255) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    progress INTEGER DEFAULT 0,
    started_at TIMESTAMP WITH TIME ZONE,
    completed_at TIMESTAMP WITH TIME ZONE,
    execution_time_seconds INTEGER,
    input_data JSONB,
    output_data JSONB,
    error_message TEXT,
    confidence_score DECIMAL(3,2),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Business ideas table
CREATE TABLE business_ideas (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    execution_id UUID REFERENCES agent_executions(id) ON DELETE CASCADE,
    idea_title VARCHAR(255),
    category VARCHAR(100),
    description TEXT,
    maslow_level VARCHAR(50),
    sdgs INTEGER[],
    market_potential_usd BIGINT,
    global_reach_percent INTEGER,
    implementation_complexity VARCHAR(20),
    time_to_market_months INTEGER,
    funding_required_usd INTEGER,
    next_steps JSONB,
    idea_score DECIMAL(3,2),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Sample data for testing
INSERT INTO companies (name, industry, description, size_category) VALUES
('TechCorp Inc.', 'Technology', 'Innovative software solutions', 'medium'),
('GreenEnergy Ltd.', 'Renewable Energy', 'Sustainable energy solutions', 'startup'),
('HealthTech Solutions', 'Healthcare', 'Digital health platforms', 'small');
```

4. **Klicken Sie auf "Run"** um die Datenbank zu erstellen

---

## 🔑 Schritt 3: API-Schlüssel sammeln

### Supabase-Schlüssel finden
1. In Ihrem Supabase-Projekt gehen Sie zu **Settings** → **API**
2. Kopieren Sie folgende Werte:
   - **Project URL** (beginnt mit https://...)
   - **anon public** Schlüssel
   - **service_role** Schlüssel (nur für Backend)

### Alle Schlüssel notieren
Erstellen Sie eine Textdatei mit folgenden Informationen:

```
SUPABASE_URL=https://ihr-projekt.supabase.co
SUPABASE_ANON_KEY=ihr-anon-schlüssel
SUPABASE_SERVICE_KEY=ihr-service-schlüssel
OPENAI_API_KEY=ihr-openai-schlüssel
LOVABLE_API_KEY=ihr-lovable-schlüssel
LOVABLE_PROJECT_ID=ihr-lovable-projekt-id
```

---

## 🌐 Schritt 4: Online-Deployment (Empfohlen)

### Option A: Vercel (Einfachste Lösung)

1. **Gehen Sie zu [vercel.com](https://vercel.com)**
2. **Melden Sie sich mit GitHub an**
3. **Klicken Sie auf "New Project"**
4. **Importieren Sie das GitHub-Repository**:
   - Wählen Sie `manus-agent-stack`
   - Klicken Sie auf "Import"
5. **Konfigurieren Sie die Umgebungsvariablen**:
   - Fügen Sie alle Ihre API-Schlüssel hinzu
   - Root Directory: `frontend/manus-dashboard`
6. **Klicken Sie auf "Deploy"**

### Option B: Railway (Für Backend)

1. **Gehen Sie zu [railway.app](https://railway.app)**
2. **Melden Sie sich mit GitHub an**
3. **Erstellen Sie ein neues Projekt**
4. **Verbinden Sie Ihr GitHub-Repository**
5. **Wählen Sie den `backend` Ordner**
6. **Fügen Sie Umgebungsvariablen hinzu**

---

## 💻 Schritt 5: Lokale Installation (Optional)

Falls Sie es lokal testen möchten:

### Windows-Benutzer

1. **Installieren Sie Node.js**:
   - Gehen Sie zu [nodejs.org](https://nodejs.org)
   - Laden Sie die LTS-Version herunter
   - Installieren Sie mit Standardeinstellungen

2. **Installieren Sie Python**:
   - Gehen Sie zu [python.org](https://python.org)
   - Laden Sie Python 3.11 herunter
   - **WICHTIG**: Aktivieren Sie "Add to PATH" bei der Installation

3. **Installieren Sie Git**:
   - Gehen Sie zu [git-scm.com](https://git-scm.com)
   - Laden Sie Git herunter und installieren Sie es

4. **Öffnen Sie die Eingabeaufforderung** (cmd)

5. **Klonen Sie das Repository**:
```bash
git clone https://github.com/IHR-GITHUB-BENUTZERNAME/manus-agent-stack.git
cd manus-agent-stack
```

6. **Erstellen Sie die .env-Datei**:
   - Kopieren Sie `.env.example` zu `.env`
   - Fügen Sie Ihre API-Schlüssel ein

7. **Installieren Sie Frontend-Abhängigkeiten**:
```bash
cd frontend/manus-dashboard
npm install
npm run dev
```

8. **In einem neuen Fenster - Backend starten**:
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

---

## 🔍 Schritt 6: Testen

### Online-Version testen
1. Öffnen Sie die Vercel-URL (wird nach Deployment angezeigt)
2. Sie sollten das Manus Agent Stack Dashboard sehen
3. Testen Sie die verschiedenen Agenten-Tabs

### Lokale Version testen
1. Frontend: [http://localhost:5173](http://localhost:5173)
2. Backend API: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## 🛠️ Fehlerbehebung

### Häufige Probleme

**Problem**: "API-Schlüssel ungültig"
- **Lösung**: Überprüfen Sie alle Umgebungsvariablen

**Problem**: "Datenbank-Verbindung fehlgeschlagen"
- **Lösung**: Stellen Sie sicher, dass das SQL-Schema in Supabase ausgeführt wurde

**Problem**: "Frontend lädt nicht"
- **Lösung**: Überprüfen Sie die Browser-Konsole (F12) auf Fehler

### Hilfe erhalten
- Erstellen Sie ein Issue im GitHub-Repository
- Überprüfen Sie die Logs in Vercel/Railway
- Kontaktieren Sie den Support

---

## 🎉 Fertig!

Herzlichen Glückwunsch! Ihr Manus Agent Stack ist jetzt einsatzbereit. Sie können:

- **Unternehmensanalysen durchführen**
- **Geschäftsideen generieren**
- **Marktanalysen erstellen**
- **Finanzmodelle entwickeln**

### Nächste Schritte
1. Testen Sie alle 8 Agenten
2. Erstellen Sie Ihre erste Analyse
3. Erkunden Sie das Dashboard
4. Passen Sie die Einstellungen an Ihre Bedürfnisse an

---

## 📞 Support

Bei Fragen oder Problemen:
- 📧 E-Mail: support@manus.ai
- 💬 GitHub Issues: Erstellen Sie ein Issue im Repository
- 📚 Dokumentation: Lesen Sie die README.md

**Viel Erfolg mit Ihrem Manus Agent Stack!** 🚀
