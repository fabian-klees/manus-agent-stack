# 💝 Lovable Integration für Manus Agent Stack

**Vollständige Anleitung zur Anbindung Ihres n8n-Workflows an Lovable**

---

## 🎯 Integration-Übersicht

Die Lovable-Integration ermöglicht:
- **Echtzeit-Updates** von Analyseergebnissen
- **Automatische Synchronisation** zwischen n8n und Lovable
- **Live-Dashboard** Updates in Ihrer Lovable-App
- **Webhook-basierte** Kommunikation
- **Bidirektionale** Datenübertragung

---

## 🔧 Lovable-Setup

### 1. Lovable-Projekt vorbereiten

```javascript
// In Ihrer Lovable-App: src/hooks/useManusIntegration.js
import { useState, useEffect } from 'react';

export const useManusIntegration = () => {
  const [agentStatus, setAgentStatus] = useState({});
  const [analysisResults, setAnalysisResults] = useState({});
  const [isConnected, setIsConnected] = useState(false);

  // WebSocket-Verbindung zu n8n
  useEffect(() => {
    const ws = new WebSocket(process.env.REACT_APP_N8N_WEBSOCKET_URL);
    
    ws.onopen = () => {
      setIsConnected(true);
      console.log('Connected to Manus Agent Stack');
    };

    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      handleManusUpdate(data);
    };

    ws.onclose = () => {
      setIsConnected(false);
      console.log('Disconnected from Manus Agent Stack');
    };

    return () => ws.close();
  }, []);

  const handleManusUpdate = (data) => {
    switch (data.type) {
      case 'agent_status_update':
        setAgentStatus(prev => ({
          ...prev,
          [data.agent_id]: data.status
        }));
        break;
      
      case 'analysis_completed':
        setAnalysisResults(prev => ({
          ...prev,
          [data.session_id]: data.results
        }));
        break;
      
      case 'new_business_ideas':
        // Handle new business ideas
        updateBusinessIdeas(data.ideas);
        break;
      
      default:
        console.log('Unknown update type:', data.type);
    }
  };

  const startAnalysis = async (companyData) => {
    try {
      const response = await fetch(`${process.env.REACT_APP_N8N_WEBHOOK_URL}/start-analysis`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(companyData)
      });
      
      return await response.json();
    } catch (error) {
      console.error('Failed to start analysis:', error);
      throw error;
    }
  };

  return {
    agentStatus,
    analysisResults,
    isConnected,
    startAnalysis
  };
};
```

### 2. Lovable-Dashboard Komponente

```javascript
// src/components/ManusAgentDashboard.jsx
import React from 'react';
import { useManusIntegration } from '../hooks/useManusIntegration';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { Progress } from '@/components/ui/progress';

const ManusAgentDashboard = () => {
  const { agentStatus, analysisResults, isConnected, startAnalysis } = useManusIntegration();

  const agents = [
    { id: 'market_analysis', name: 'Marktanalyse', icon: '📊' },
    { id: 'finance_model', name: 'Finanzmodell', icon: '💰' },
    { id: 'legal_due_diligence', name: 'Rechtsprüfung', icon: '⚖️' },
    { id: 'esg_mapping', name: 'ESG-Analyse', icon: '🌱' },
    { id: 'source_verification', name: 'Quellenprüfung', icon: '🔍' },
    { id: 'ui_optimization', name: 'UX-Optimierung', icon: '🎨' },
    { id: 'idea_generator', name: 'Ideengenerator', icon: '💡' },
    { id: 'dossier_compiler', name: 'Dossier-Compiler', icon: '📋' }
  ];

  const handleStartAnalysis = async () => {
    try {
      await startAnalysis({
        company_name: 'Demo Corporation',
        industry: 'Technology',
        session_id: `session_${Date.now()}`
      });
    } catch (error) {
      console.error('Analysis start failed:', error);
    }
  };

  return (
    <div className="p-6 space-y-6">
      {/* Connection Status */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <span className={`w-3 h-3 rounded-full ${isConnected ? 'bg-green-500' : 'bg-red-500'}`}></span>
            Manus Agent Stack
            <Badge variant={isConnected ? 'default' : 'destructive'}>
              {isConnected ? 'Verbunden' : 'Getrennt'}
            </Badge>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <Button onClick={handleStartAnalysis} disabled={!isConnected}>
            Neue Analyse starten
          </Button>
        </CardContent>
      </Card>

      {/* Agent Status Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {agents.map(agent => {
          const status = agentStatus[agent.id] || 'idle';
          const progress = status === 'processing' ? 65 : status === 'completed' ? 100 : 0;
          
          return (
            <Card key={agent.id}>
              <CardHeader className="pb-2">
                <CardTitle className="text-sm flex items-center gap-2">
                  <span className="text-lg">{agent.icon}</span>
                  {agent.name}
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-2">
                  <Badge 
                    variant={
                      status === 'completed' ? 'default' : 
                      status === 'processing' ? 'secondary' : 
                      status === 'error' ? 'destructive' : 'outline'
                    }
                  >
                    {status === 'idle' ? 'Bereit' :
                     status === 'processing' ? 'Läuft' :
                     status === 'completed' ? 'Fertig' :
                     status === 'error' ? 'Fehler' : 'Unbekannt'}
                  </Badge>
                  {status === 'processing' && (
                    <Progress value={progress} className="w-full" />
                  )}
                </div>
              </CardContent>
            </Card>
          );
        })}
      </div>

      {/* Results Display */}
      {Object.keys(analysisResults).length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>Analyseergebnisse</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {Object.entries(analysisResults).map(([sessionId, results]) => (
                <div key={sessionId} className="p-4 border rounded-lg">
                  <h4 className="font-semibold mb-2">Session: {sessionId}</h4>
                  <pre className="text-sm bg-gray-100 p-2 rounded overflow-auto">
                    {JSON.stringify(results, null, 2)}
                  </pre>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  );
};

export default ManusAgentDashboard;
```

---

## 🔗 n8n zu Lovable Webhooks

### 1. Lovable Webhook-Empfänger

```javascript
// In Ihrer Lovable-App: src/api/webhooks.js
export const setupWebhookHandlers = () => {
  // Webhook-Endpunkt für n8n-Updates
  const handleN8nWebhook = async (req, res) => {
    try {
      const { type, data, timestamp } = req.body;
      
      switch (type) {
        case 'agent_started':
          await updateAgentStatus(data.agent_id, 'processing');
          break;
          
        case 'agent_completed':
          await updateAgentStatus(data.agent_id, 'completed');
          await saveAnalysisResults(data.session_id, data.results);
          break;
          
        case 'agent_error':
          await updateAgentStatus(data.agent_id, 'error');
          await logError(data.error_message);
          break;
          
        case 'business_ideas_generated':
          await savBusinessIdeas(data.ideas);
          break;
          
        case 'dossier_completed':
          await notifyDossierReady(data.session_id, data.dossier_url);
          break;
          
        default:
          console.log('Unknown webhook type:', type);
      }
      
      res.status(200).json({ success: true });
    } catch (error) {
      console.error('Webhook handling error:', error);
      res.status(500).json({ error: error.message });
    }
  };

  return { handleN8nWebhook };
};
```

### 2. n8n Lovable-Sync Node

```json
{
  "name": "Lovable Sync Node",
  "parameters": {
    "url": "https://ihr-lovable-app.lovable.app/api/webhooks/n8n",
    "authentication": "predefinedCredentialType",
    "nodeCredentialType": "httpHeaderAuth",
    "sendBody": true,
    "bodyParameters": {
      "values": [
        {
          "name": "type",
          "value": "={{ $json.webhook_type }}"
        },
        {
          "name": "data",
          "value": "={{ JSON.stringify($json.data) }}"
        },
        {
          "name": "timestamp",
          "value": "={{ new Date().toISOString() }}"
        },
        {
          "name": "source",
          "value": "manus_agent_stack"
        }
      ]
    },
    "options": {
      "timeout": 10000,
      "retry": {
        "enabled": true,
        "maxRetries": 3
      }
    }
  },
  "id": "lovable-sync",
  "name": "Sync to Lovable",
  "type": "n8n-nodes-base.httpRequest",
  "typeVersion": 4
}
```

---

## 📊 Real-time Dashboard Updates

### 1. WebSocket-Integration

```javascript
// Lovable WebSocket-Handler
class ManusWebSocketManager {
  constructor() {
    this.ws = null;
    this.reconnectAttempts = 0;
    this.maxReconnectAttempts = 5;
  }

  connect() {
    try {
      this.ws = new WebSocket(process.env.REACT_APP_N8N_WEBSOCKET_URL);
      
      this.ws.onopen = () => {
        console.log('Connected to Manus Agent Stack');
        this.reconnectAttempts = 0;
        this.sendHeartbeat();
      };

      this.ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        this.handleMessage(data);
      };

      this.ws.onclose = () => {
        console.log('Disconnected from Manus Agent Stack');
        this.attemptReconnect();
      };

      this.ws.onerror = (error) => {
        console.error('WebSocket error:', error);
      };
    } catch (error) {
      console.error('Failed to connect:', error);
      this.attemptReconnect();
    }
  }

  handleMessage(data) {
    // Dispatch to appropriate handlers
    switch (data.type) {
      case 'agent_progress':
        this.updateAgentProgress(data.agent_id, data.progress);
        break;
      case 'live_metrics':
        this.updateDashboardMetrics(data.metrics);
        break;
      case 'new_ideas':
        this.displayNewIdeas(data.ideas);
        break;
    }
  }

  sendHeartbeat() {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify({ type: 'heartbeat' }));
      setTimeout(() => this.sendHeartbeat(), 30000); // Every 30 seconds
    }
  }

  attemptReconnect() {
    if (this.reconnectAttempts < this.maxReconnectAttempts) {
      this.reconnectAttempts++;
      const delay = Math.pow(2, this.reconnectAttempts) * 1000;
      setTimeout(() => this.connect(), delay);
    }
  }
}
```

### 2. Live-Metriken Dashboard

```javascript
// src/components/LiveMetricsDashboard.jsx
import React, { useState, useEffect } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const LiveMetricsDashboard = () => {
  const [metrics, setMetrics] = useState({
    totalAnalyses: 0,
    activeAgents: 0,
    ideasGenerated: 0,
    avgProcessingTime: 0,
    successRate: 100
  });

  const [chartData, setChartData] = useState([]);

  useEffect(() => {
    // WebSocket-Updates für Live-Metriken
    const ws = new WebSocket(process.env.REACT_APP_N8N_METRICS_WS);
    
    ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      if (data.type === 'metrics_update') {
        setMetrics(data.metrics);
        setChartData(prev => [...prev.slice(-20), {
          time: new Date().toLocaleTimeString(),
          analyses: data.metrics.totalAnalyses,
          ideas: data.metrics.ideasGenerated
        }]);
      }
    };

    return () => ws.close();
  }, []);

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4 mb-6">
      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium">Analysen Total</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="text-2xl font-bold">{metrics.totalAnalyses}</div>
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium">Aktive Agenten</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="text-2xl font-bold text-blue-600">{metrics.activeAgents}</div>
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium">Ideen generiert</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="text-2xl font-bold text-green-600">{metrics.ideasGenerated.toLocaleString()}</div>
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium">Ø Verarbeitungszeit</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="text-2xl font-bold">{metrics.avgProcessingTime}min</div>
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium">Erfolgsrate</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="text-2xl font-bold text-green-600">{metrics.successRate}%</div>
        </CardContent>
      </Card>

      {/* Live Chart */}
      <Card className="col-span-full">
        <CardHeader>
          <CardTitle>Live-Performance</CardTitle>
        </CardHeader>
        <CardContent>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="time" />
              <YAxis />
              <Tooltip />
              <Line type="monotone" dataKey="analyses" stroke="#8884d8" strokeWidth={2} />
              <Line type="monotone" dataKey="ideas" stroke="#82ca9d" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </CardContent>
      </Card>
    </div>
  );
};

export default LiveMetricsDashboard;
```

---

## 🚀 Deployment-Checklist

### ✅ Lovable-Seite vorbereiten
- [ ] Webhook-Endpunkte implementiert
- [ ] WebSocket-Verbindung konfiguriert
- [ ] Dashboard-Komponenten erstellt
- [ ] Umgebungsvariablen gesetzt

### ✅ n8n-Workflows konfigurieren
- [ ] Alle 8 Agent-Workflows importiert
- [ ] Lovable-Credentials hinzugefügt
- [ ] Webhook-URLs konfiguriert
- [ ] Error-Handling aktiviert

### ✅ Integration testen
- [ ] Webhook-Verbindung testen
- [ ] WebSocket-Updates prüfen
- [ ] End-to-End-Analyse durchführen
- [ ] Performance-Monitoring aktivieren

---

## 🔧 Troubleshooting

### Häufige Probleme

**Problem**: WebSocket-Verbindung bricht ab
```javascript
// Lösung: Robuste Reconnect-Logik
const reconnectWithBackoff = (attempt = 1) => {
  const delay = Math.min(1000 * Math.pow(2, attempt), 30000);
  setTimeout(() => {
    console.log(`Reconnect attempt ${attempt}`);
    connect();
  }, delay);
};
```

**Problem**: Webhook-Timeouts
```javascript
// Lösung: Retry-Mechanismus
const sendWithRetry = async (data, maxRetries = 3) => {
  for (let i = 0; i < maxRetries; i++) {
    try {
      await fetch(webhookUrl, {
        method: 'POST',
        body: JSON.stringify(data),
        timeout: 10000
      });
      return;
    } catch (error) {
      if (i === maxRetries - 1) throw error;
      await new Promise(resolve => setTimeout(resolve, 1000 * (i + 1)));
    }
  }
};
```

**Problem**: Daten-Synchronisation
```javascript
// Lösung: Checksummen für Datenintegrität
const validateDataSync = (localData, remoteData) => {
  const localHash = generateHash(localData);
  const remoteHash = generateHash(remoteData);
  return localHash === remoteHash;
};
```

---

## 📈 Performance-Optimierung

### 1. Batch-Updates
```javascript
// Sammle Updates und sende in Batches
class UpdateBatcher {
  constructor(batchSize = 10, flushInterval = 5000) {
    this.batch = [];
    this.batchSize = batchSize;
    this.flushInterval = flushInterval;
    this.startFlushTimer();
  }

  addUpdate(update) {
    this.batch.push(update);
    if (this.batch.length >= this.batchSize) {
      this.flush();
    }
  }

  flush() {
    if (this.batch.length > 0) {
      this.sendBatch(this.batch);
      this.batch = [];
    }
  }
}
```

### 2. Caching-Strategie
```javascript
// Cache für häufig abgerufene Daten
const cache = new Map();
const CACHE_TTL = 5 * 60 * 1000; // 5 Minuten

const getCachedData = (key) => {
  const cached = cache.get(key);
  if (cached && Date.now() - cached.timestamp < CACHE_TTL) {
    return cached.data;
  }
  return null;
};
```

---

**🎉 Mit dieser Integration haben Sie eine vollständig automatisierte Pipeline von n8n zu Lovable!**
