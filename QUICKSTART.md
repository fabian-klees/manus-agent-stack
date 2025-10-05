# ⚡ Manus Agent Stack - Schnellstart (5 Minuten)

**Die schnellste Art, Ihren Agent Stack online zu bringen!**

---

## 🎯 Was Sie brauchen (2 Minuten)

1. **GitHub-Konto** → [github.com](https://github.com) (kostenlos)
2. **Supabase-Konto** → [supabase.com](https://supabase.com) (kostenlos)
3. **OpenAI-Konto** → [platform.openai.com](https://platform.openai.com) (5€ Startguthaben)
4. **Vercel-Konto** → [vercel.com](https://vercel.com) (kostenlos)

---

## 🚀 Schritt 1: Repository erstellen (30 Sekunden)

1. Gehen Sie zu diesem GitHub-Repository
2. Klicken Sie auf **"Fork"** (oben rechts)
3. Das Repository wird in Ihr GitHub-Konto kopiert

---

## 🗄️ Schritt 2: Datenbank einrichten (1 Minute)

1. **Supabase öffnen** → Neues Projekt erstellen
2. **SQL Editor öffnen** (linke Seitenleiste)
3. **Diesen Code einfügen und ausführen**:

```sql
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE companies (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    industry VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE analysis_sessions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID REFERENCES companies(id),
    status VARCHAR(50) DEFAULT 'pending',
    total_progress INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

INSERT INTO companies (name, industry) VALUES 
('Demo Corp', 'Technology'),
('Test GmbH', 'Consulting');
```

4. **API-Schlüssel kopieren** (Settings → API):
   - Project URL
   - anon public Key

---

## 🔑 Schritt 3: OpenAI-Schlüssel holen (30 Sekunden)

1. **OpenAI Platform öffnen** → API Keys
2. **"Create new secret key"** klicken
3. **Schlüssel kopieren** (wird nur einmal angezeigt!)

---

## 🌐 Schritt 4: Online deployen (1 Minute)

1. **Vercel öffnen** → Mit GitHub anmelden
2. **"New Project"** → Ihr geforktes Repository wählen
3. **Root Directory**: `frontend/manus-dashboard`
4. **Environment Variables hinzufügen**:
   ```
   REACT_APP_SUPABASE_URL=ihre-supabase-url
   REACT_APP_SUPABASE_ANON_KEY=ihr-supabase-key
   REACT_APP_API_URL=https://ihr-backend.vercel.app
   ```
5. **Deploy klicken**

---

## 🎉 Fertig!

**Ihre App ist jetzt live unter der Vercel-URL!**

### ✅ Was funktioniert:
- Dashboard mit 8 Agenten
- Moderne Benutzeroberfläche
- Responsive Design
- Echtzeit-Updates

### 🔄 Nächste Schritte:
1. **Backend deployen** (für vollständige Funktionalität)
2. **Lovable integrieren** (optional)
3. **Eigene Analysen erstellen**

---

## 🆘 Probleme?

**Häufigste Lösungen:**
- **Weiße Seite?** → Browser-Cache leeren (Strg+F5)
- **API-Fehler?** → Umgebungsvariablen prüfen
- **Deployment fehlgeschlagen?** → Repository-Struktur prüfen

**Schnelle Hilfe:**
- 📧 support@manus.ai
- 💬 GitHub Issues erstellen
- 📱 Screenshots der Fehlermeldung senden

---

**🎯 Ziel erreicht: Ihr Manus Agent Stack läuft in unter 5 Minuten!**
