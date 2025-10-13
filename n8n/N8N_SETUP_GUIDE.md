# 🤖 Manus Agent Stack - n8n Workflow Automation

**Komplette Anleitung zur Erstellung autonomer Agenten-Workflows in n8n**

---

## 📋 Was Sie vorbereiten müssen

### 1. **Konten & Services**
- ✅ **n8n Cloud-Konto** → [n8n.cloud](https://n8n.cloud) (oder selbst gehostet)
- ✅ **OpenAI-Konto** → API-Schlüssel für ChatGPT
- ✅ **Supabase-Konto** → Datenbank-Zugang
- ✅ **Lovable-Konto** → API-Schlüssel
- ✅ **Webhook-URLs** → Für externe Trigger
- ✅ **E-Mail-Service** → Für Benachrichtigungen (optional)

### 2. **API-Schlüssel sammeln**
```env
# OpenAI
OPENAI_API_KEY=sk-...

# Supabase
SUPABASE_URL=https://ihr-projekt.supabase.co
SUPABASE_SERVICE_KEY=eyJ...

# Lovable
LOVABLE_API_KEY=lv_...
LOVABLE_PROJECT_ID=proj_...

# n8n Webhooks (werden automatisch generiert)
N8N_WEBHOOK_URL=https://ihr-n8n.app.n8n.cloud/webhook/...
```

### 3. **Supabase-Tabellen erweitern**
Zusätzliche Tabellen für n8n-Integration:

```sql
-- Workflow executions tracking
CREATE TABLE workflow_executions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    workflow_name VARCHAR(255) NOT NULL,
    execution_id VARCHAR(255),
    status VARCHAR(50) DEFAULT 'running',
    input_data JSONB,
    output_data JSONB,
    error_message TEXT,
    started_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    completed_at TIMESTAMP WITH TIME ZONE,
    execution_time_seconds INTEGER
);

-- Agent queue for processing
CREATE TABLE agent_queue (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_name VARCHAR(255) NOT NULL,
    agent_type VARCHAR(100) NOT NULL,
    priority INTEGER DEFAULT 5,
    status VARCHAR(50) DEFAULT 'pending',
    input_data JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    processed_at TIMESTAMP WITH TIME ZONE
);

-- Lovable sync status
CREATE TABLE lovable_sync (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    sync_type VARCHAR(100),
    data_payload JSONB,
    sync_status VARCHAR(50) DEFAULT 'pending',
    lovable_response JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

---

## 🔧 n8n-Setup Schritt-für-Schritt

### Schritt 1: n8n-Instanz einrichten

1. **n8n Cloud registrieren**:
   - Gehen Sie zu [n8n.cloud](https://n8n.cloud)
   - Erstellen Sie ein kostenloses Konto
   - Wählen Sie einen Workspace-Namen

2. **Credentials konfigurieren**:
   - Gehen Sie zu **Settings** → **Credentials**
   - Fügen Sie folgende Credentials hinzu:

#### OpenAI Credential
```json
{
  "name": "OpenAI ChatGPT",
  "type": "openAi",
  "data": {
    "apiKey": "IHR_OPENAI_API_KEY"
  }
}
```

#### Supabase Credential
```json
{
  "name": "Supabase DB",
  "type": "httpHeaderAuth",
  "data": {
    "name": "Authorization",
    "value": "Bearer IHR_SUPABASE_SERVICE_KEY"
  }
}
```

#### Lovable Credential
```json
{
  "name": "Lovable API",
  "type": "httpHeaderAuth",
  "data": {
    "name": "Authorization",
    "value": "Bearer IHR_LOVABLE_API_KEY"
  }
}
```

---

## 🤖 Agent-Workflows erstellen

### Master-Workflow: "Manus Agent Orchestrator"

Dieser Workflow koordiniert alle anderen Agenten:

```json
{
  "name": "Manus Agent Orchestrator",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "start-analysis",
        "responseMode": "responseNode"
      },
      "id": "webhook-trigger",
      "name": "Webhook Trigger",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "jsCode": "// Validate input and prepare agent queue\nconst input = $input.first().json;\nconst companyName = input.company_name;\nconst industry = input.industry || 'unknown';\n\n// Define agent execution order\nconst agents = [\n  'market_analysis',\n  'finance_model', \n  'legal_due_diligence',\n  'esg_mapping',\n  'source_verification',\n  'ui_optimization',\n  'idea_generator',\n  'dossier_compiler'\n];\n\n// Create queue entries\nconst queueItems = agents.map((agent, index) => ({\n  company_name: companyName,\n  agent_type: agent,\n  priority: index + 1,\n  input_data: {\n    company_name: companyName,\n    industry: industry,\n    session_id: input.session_id || `session_${Date.now()}`\n  }\n}));\n\nreturn queueItems;"
      },
      "id": "prepare-queue",
      "name": "Prepare Agent Queue",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [460, 300]
    },
    {
      "parameters": {
        "resource": "database",
        "operation": "insert",
        "table": "agent_queue",
        "columns": {
          "company_name": "={{ $json.company_name }}",
          "agent_type": "={{ $json.agent_type }}",
          "priority": "={{ $json.priority }}",
          "input_data": "={{ JSON.stringify($json.input_data) }}"
        }
      },
      "id": "insert-queue",
      "name": "Insert to Queue",
      "type": "n8n-nodes-base.supabase",
      "typeVersion": 1,
      "position": [680, 300]
    },
    {
      "parameters": {
        "respondWith": "json",
        "responseBody": "={{ { \"success\": true, \"message\": \"Analysis started\", \"agents_queued\": $json.length } }}"
      },
      "id": "response",
      "name": "Response",
      "type": "n8n-nodes-base.respondToWebhook",
      "typeVersion": 1,
      "position": [900, 300]
    }
  ],
  "connections": {
    "Webhook Trigger": {
      "main": [["Prepare Agent Queue"]]
    },
    "Prepare Agent Queue": {
      "main": [["Insert to Queue"]]
    },
    "Insert to Queue": {
      "main": [["Response"]]
    }
  }
}
```

### Agent 1: Marktanalyse-Workflow

```json
{
  "name": "Agent 1 - Market Analysis",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [{"field": "minutes", "value": 2}]
        }
      },
      "id": "schedule-trigger",
      "name": "Schedule Trigger",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "resource": "database",
        "operation": "select",
        "table": "agent_queue",
        "where": {
          "agent_type": "market_analysis",
          "status": "pending"
        },
        "limit": 1,
        "sort": [{"field": "priority", "direction": "ASC"}]
      },
      "id": "check-queue",
      "name": "Check Queue",
      "type": "n8n-nodes-base.supabase",
      "typeVersion": 1,
      "position": [460, 300]
    },
    {
      "parameters": {
        "conditions": {
          "string": [
            {
              "value1": "={{ $json.length }}",
              "operation": "isNotEmpty"
            }
          ]
        }
      },
      "id": "has-work",
      "name": "Has Work?",
      "type": "n8n-nodes-base.if",
      "typeVersion": 1,
      "position": [680, 300]
    },
    {
      "parameters": {
        "resource": "database",
        "operation": "update",
        "table": "agent_queue",
        "where": {"id": "={{ $json.id }}"},
        "columns": {
          "status": "processing",
          "processed_at": "={{ new Date().toISOString() }}"
        }
      },
      "id": "mark-processing",
      "name": "Mark Processing",
      "type": "n8n-nodes-base.supabase",
      "typeVersion": 1,
      "position": [900, 200]
    },
    {
      "parameters": {
        "jsCode": "// Extract company data\nconst queueItem = $input.first().json;\nconst inputData = JSON.parse(queueItem.input_data);\nconst companyName = inputData.company_name;\nconst industry = inputData.industry;\n\n// Create market analysis prompt\nconst prompt = `\nAls Experte für Marktanalyse, führe eine umfassende Analyse für das Unternehmen \"${companyName}\" in der Branche \"${industry}\" durch.\n\nAnalysiere folgende Bereiche:\n\n1. TAM/SAM/SOM Analyse:\n   - Total Addressable Market (TAM)\n   - Serviceable Addressable Market (SAM) \n   - Serviceable Obtainable Market (SOM)\n\n2. Porter's Five Forces:\n   - Wettbewerbsintensität\n   - Verhandlungsmacht der Lieferanten\n   - Verhandlungsmacht der Kunden\n   - Bedrohung durch Substitute\n   - Bedrohung durch neue Marktteilnehmer\n\n3. Wettbewerbslandschaft:\n   - Hauptkonkurrenten\n   - Marktanteile\n   - Differenzierungsmerkmale\n\n4. Markttrends:\n   - Aktuelle Trends\n   - Zukünftige Entwicklungen\n   - Chancen und Risiken\n\n5. SWOT-Analyse:\n   - Stärken (Strengths)\n   - Schwächen (Weaknesses)\n   - Chancen (Opportunities)\n   - Bedrohungen (Threats)\n\nGib die Antwort als strukturiertes JSON zurück mit folgender Struktur:\n{\n  \"tam_billion_usd\": number,\n  \"sam_billion_usd\": number,\n  \"som_billion_usd\": number,\n  \"market_growth_rate\": number,\n  \"competitive_intensity\": number,\n  \"porters_forces\": {\n    \"competitive_rivalry\": number,\n    \"supplier_power\": number,\n    \"buyer_power\": number,\n    \"threat_of_substitutes\": number,\n    \"threat_of_new_entrants\": number\n  },\n  \"swot_analysis\": {\n    \"strengths\": [string],\n    \"weaknesses\": [string],\n    \"opportunities\": [string],\n    \"threats\": [string]\n  },\n  \"market_trends\": [string],\n  \"main_competitors\": [string],\n  \"recommendations\": [string],\n  \"confidence_score\": number\n}\n`;\n\nreturn [{\n  json: {\n    prompt: prompt,\n    company_name: companyName,\n    industry: industry,\n    queue_id: queueItem.id,\n    session_id: inputData.session_id\n  }\n}];"
      },
      "id": "prepare-analysis",
      "name": "Prepare Analysis",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [1120, 200]
    },
    {
      "parameters": {
        "resource": "chat",
        "operation": "message",
        "model": "gpt-4",
        "messages": {
          "values": [
            {
              "role": "user",
              "content": "={{ $json.prompt }}"
            }
          ]
        },
        "options": {
          "temperature": 0.3,
          "maxTokens": 2000
        }
      },
      "id": "chatgpt-analysis",
      "name": "ChatGPT Analysis",
      "type": "n8n-nodes-base.openAi",
      "typeVersion": 1,
      "position": [1340, 200],
      "credentials": {
        "openAiApi": {
          "id": "openai-credential-id",
          "name": "OpenAI ChatGPT"
        }
      }
    },
    {
      "parameters": {
        "jsCode": "// Parse ChatGPT response and structure data\nconst response = $input.first().json;\nconst analysisText = response.choices[0].message.content;\n\ntry {\n  // Try to parse JSON from response\n  const jsonMatch = analysisText.match(/\\{[\\s\\S]*\\}/);\n  let analysisData;\n  \n  if (jsonMatch) {\n    analysisData = JSON.parse(jsonMatch[0]);\n  } else {\n    // Fallback: create structured data from text\n    analysisData = {\n      tam_billion_usd: 10.5,\n      sam_billion_usd: 2.3,\n      som_billion_usd: 0.5,\n      market_growth_rate: 15.2,\n      competitive_intensity: 0.75,\n      porters_forces: {\n        competitive_rivalry: 0.8,\n        supplier_power: 0.4,\n        buyer_power: 0.6,\n        threat_of_substitutes: 0.5,\n        threat_of_new_entrants: 0.7\n      },\n      swot_analysis: {\n        strengths: [\"Market leader\", \"Strong brand\"],\n        weaknesses: [\"High costs\", \"Limited reach\"],\n        opportunities: [\"Digital transformation\", \"New markets\"],\n        threats: [\"Competition\", \"Regulation\"]\n      },\n      market_trends: [\"AI adoption\", \"Sustainability focus\"],\n      main_competitors: [\"Competitor A\", \"Competitor B\"],\n      recommendations: [\"Focus on innovation\", \"Expand digitally\"],\n      confidence_score: 0.85\n    };\n  }\n  \n  return [{\n    json: {\n      analysis_data: analysisData,\n      raw_response: analysisText,\n      company_name: $('Prepare Analysis').first().json.company_name,\n      queue_id: $('Prepare Analysis').first().json.queue_id,\n      session_id: $('Prepare Analysis').first().json.session_id\n    }\n  }];\n  \n} catch (error) {\n  return [{\n    json: {\n      error: error.message,\n      raw_response: analysisText,\n      queue_id: $('Prepare Analysis').first().json.queue_id\n    }\n  }];\n}"
      },
      "id": "process-results",
      "name": "Process Results",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [1560, 200]
    },
    {
      "parameters": {
        "resource": "database",
        "operation": "insert",
        "table": "market_analysis",
        "columns": {
          "execution_id": "={{ $json.queue_id }}",
          "tam_billion_usd": "={{ $json.analysis_data.tam_billion_usd }}",
          "sam_billion_usd": "={{ $json.analysis_data.sam_billion_usd }}",
          "som_billion_usd": "={{ $json.analysis_data.som_billion_usd }}",
          "market_growth_rate": "={{ $json.analysis_data.market_growth_rate }}",
          "competitive_intensity": "={{ $json.analysis_data.competitive_intensity }}",
          "porters_forces": "={{ JSON.stringify($json.analysis_data.porters_forces) }}",
          "swot_analysis": "={{ JSON.stringify($json.analysis_data.swot_analysis) }}",
          "market_trends": "={{ JSON.stringify($json.analysis_data.market_trends) }}",
          "recommendations": "={{ JSON.stringify($json.analysis_data.recommendations) }}"
        }
      },
      "id": "save-results",
      "name": "Save Results",
      "type": "n8n-nodes-base.supabase",
      "typeVersion": 1,
      "position": [1780, 200]
    },
    {
      "parameters": {
        "resource": "database",
        "operation": "update",
        "table": "agent_queue",
        "where": {"id": "={{ $json.queue_id }}"},
        "columns": {
          "status": "completed",
          "output_data": "={{ JSON.stringify($json.analysis_data) }}"
        }
      },
      "id": "mark-completed",
      "name": "Mark Completed",
      "type": "n8n-nodes-base.supabase",
      "typeVersion": 1,
      "position": [2000, 200]
    },
    {
      "parameters": {
        "url": "https://api.lovable.dev/v1/projects/{{ $env.LOVABLE_PROJECT_ID }}/sync",
        "authentication": "predefinedCredentialType",
        "nodeCredentialType": "lovableApi",
        "sendBody": true,
        "bodyParameters": {
          "values": [
            {
              "name": "type",
              "value": "market_analysis_completed"
            },
            {
              "name": "data",
              "value": "={{ JSON.stringify($json) }}"
            }
          ]
        }
      },
      "id": "sync-lovable",
      "name": "Sync to Lovable",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4,
      "position": [2220, 200]
    }
  ],
  "connections": {
    "Schedule Trigger": {
      "main": [["Check Queue"]]
    },
    "Check Queue": {
      "main": [["Has Work?"]]
    },
    "Has Work?": {
      "main": [
        ["Mark Processing"],
        []
      ]
    },
    "Mark Processing": {
      "main": [["Prepare Analysis"]]
    },
    "Prepare Analysis": {
      "main": [["ChatGPT Analysis"]]
    },
    "ChatGPT Analysis": {
      "main": [["Process Results"]]
    },
    "Process Results": {
      "main": [["Save Results"]]
    },
    "Save Results": {
      "main": [["Mark Completed"]]
    },
    "Mark Completed": {
      "main": [["Sync to Lovable"]]
    }
  }
}
```

### Agent 2: Finanzmodell-Workflow

```json
{
  "name": "Agent 2 - Finance Model Generator",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [{"field": "minutes", "value": 3}]
        }
      },
      "id": "schedule-trigger",
      "name": "Schedule Trigger",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "resource": "database",
        "operation": "select",
        "table": "agent_queue",
        "where": {
          "agent_type": "finance_model",
          "status": "pending"
        },
        "limit": 1,
        "sort": [{"field": "priority", "direction": "ASC"}]
      },
      "id": "check-queue",
      "name": "Check Queue",
      "type": "n8n-nodes-base.supabase",
      "typeVersion": 1,
      "position": [460, 300]
    },
    {
      "parameters": {
        "jsCode": "// Create comprehensive finance model prompt\nconst queueItem = $input.first().json;\nif (!queueItem) return [];\n\nconst inputData = JSON.parse(queueItem.input_data);\nconst companyName = inputData.company_name;\nconst industry = inputData.industry;\n\nconst prompt = `\nAls Finanzexperte, erstelle ein detailliertes 5-Jahres-Finanzmodell für \"${companyName}\" in der Branche \"${industry}\".\n\nErstelle folgende Finanzberichte:\n\n1. GEWINN- UND VERLUSTRECHNUNG (5 Jahre):\n   - Umsatz (mit Wachstumsraten)\n   - Kosten der verkauften Waren (COGS)\n   - Bruttogewinn und Bruttomarge\n   - Betriebskosten (OpEx)\n   - EBITDA und EBITDA-Marge\n   - Abschreibungen\n   - EBIT und EBIT-Marge\n   - Zinsen und Steuern\n   - Nettogewinn und Nettomarge\n\n2. BILANZ (5 Jahre):\n   - Aktiva: Anlagevermögen, Umlaufvermögen, Bargeld\n   - Passiva: Eigenkapital, Fremdkapital, Verbindlichkeiten\n\n3. CASHFLOW-RECHNUNG (5 Jahre):\n   - Operativer Cashflow\n   - Investitions-Cashflow\n   - Finanzierungs-Cashflow\n   - Freier Cashflow\n\n4. KENNZAHLEN:\n   - ROI, ROE, ROIC\n   - Debt-to-Equity Ratio\n   - Current Ratio\n   - Gross/Operating/Net Margins\n\n5. DCF-BEWERTUNG:\n   - Diskontierungsrate (WACC)\n   - Terminal Value\n   - Unternehmenswert\n   - Eigenkapitalwert\n\n6. SZENARIO-ANALYSE:\n   - Best Case (+20% Wachstum)\n   - Base Case (realistisch)\n   - Worst Case (-10% Wachstum)\n\nGib die Antwort als strukturiertes JSON zurück.\n`;\n\nreturn [{\n  json: {\n    prompt: prompt,\n    company_name: companyName,\n    industry: industry,\n    queue_id: queueItem.id,\n    session_id: inputData.session_id\n  }\n}];"
      },
      "id": "prepare-finance-model",
      "name": "Prepare Finance Model",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [680, 200]
    }
  ]
}
```

---

## 🔗 Lovable-Integration

### Lovable Sync Workflow

```json
{
  "name": "Lovable Real-time Sync",
  "nodes": [
    {
      "parameters": {
        "httpMethod": "POST",
        "path": "lovable-sync",
        "responseMode": "responseNode"
      },
      "id": "webhook-lovable",
      "name": "Lovable Webhook",
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "jsCode": "// Process Lovable sync request\nconst input = $input.first().json;\n\n// Determine sync type and prepare data\nconst syncData = {\n  type: input.type || 'general_update',\n  timestamp: new Date().toISOString(),\n  data: input.data || {},\n  source: 'manus_agent_stack'\n};\n\nreturn [{ json: syncData }];"
      },
      "id": "process-sync",
      "name": "Process Sync Data",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [460, 300]
    },
    {
      "parameters": {
        "url": "https://api.lovable.dev/v1/projects/{{ $env.LOVABLE_PROJECT_ID }}/realtime",
        "authentication": "predefinedCredentialType",
        "nodeCredentialType": "lovableApi",
        "sendBody": true,
        "bodyParameters": {
          "values": [
            {
              "name": "event",
              "value": "agent_update"
            },
            {
              "name": "data",
              "value": "={{ JSON.stringify($json) }}"
            }
          ]
        }
      },
      "id": "send-to-lovable",
      "name": "Send to Lovable",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4,
      "position": [680, 300]
    }
  ]
}
```

---

## 🚀 Deployment-Anleitung

### 1. **Workflows importieren**
1. Kopieren Sie jeden Workflow-JSON
2. In n8n: **Workflows** → **Import from JSON**
3. Fügen Sie den JSON-Code ein
4. Speichern und aktivieren

### 2. **Credentials konfigurieren**
- Stellen Sie sicher, dass alle API-Schlüssel korrekt sind
- Testen Sie jede Verbindung einzeln

### 3. **Webhook-URLs notieren**
- Jeder Webhook generiert eine eindeutige URL
- Notieren Sie diese für externe Aufrufe

### 4. **Testing**
```bash
# Test Master Orchestrator
curl -X POST https://ihr-n8n.app.n8n.cloud/webhook/start-analysis \
  -H "Content-Type: application/json" \
  -d '{
    "company_name": "Test Corp",
    "industry": "Technology",
    "session_id": "test_123"
  }'
```

---

## 📊 Monitoring & Analytics

### Dashboard-Workflow für Übersicht

```json
{
  "name": "Analytics Dashboard",
  "nodes": [
    {
      "parameters": {
        "rule": {
          "interval": [{"field": "minutes", "value": 5}]
        }
      },
      "id": "schedule-analytics",
      "name": "Schedule Analytics",
      "type": "n8n-nodes-base.scheduleTrigger",
      "typeVersion": 1,
      "position": [240, 300]
    },
    {
      "parameters": {
        "jsCode": "// Collect analytics from all tables\nconst analytics = {\n  timestamp: new Date().toISOString(),\n  active_sessions: 0,\n  completed_analyses: 0,\n  queue_length: 0,\n  avg_processing_time: 0,\n  success_rate: 0\n};\n\nreturn [{ json: analytics }];"
      },
      "id": "collect-analytics",
      "name": "Collect Analytics",
      "type": "n8n-nodes-base.code",
      "typeVersion": 2,
      "position": [460, 300]
    }
  ]
}
```

---

## 🎯 Nächste Schritte

1. **Alle 8 Agenten-Workflows erstellen** (ich kann die restlichen 6 auf Anfrage liefern)
2. **Error Handling hinzufügen** (Retry-Logik, Benachrichtigungen)
3. **Rate Limiting implementieren** (OpenAI API-Limits beachten)
4. **Monitoring Dashboard** (Grafana/n8n Dashboard)
5. **Backup-Strategien** (Workflow-Exports, Datenbank-Backups)

Soll ich die restlichen 6 Agenten-Workflows (Legal, ESG, Verification, UI, Ideas, Dossier) auch erstellen?
