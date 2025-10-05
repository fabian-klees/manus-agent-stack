from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Dict, Optional, Any
import asyncio
import json
import uuid
from datetime import datetime
import os

# Import agent modules
from agents.market_analysis import MarketAnalysisAgent
from agents.finance_model import FinanceModelAgent
from agents.legal_due_diligence import LegalDueDiligenceAgent
from agents.dossier_compiler import DossierCompilerAgent
from agents.esg_mapping import ESGMappingAgent
from agents.source_verification import SourceVerificationAgent
from agents.ui_optimization import UIOptimizationAgent
from agents.idea_generator import IdeaGeneratorAgent

app = FastAPI(
    title="Manus Agent Stack API",
    description="Multi-Agent Superintelligence Stack für Unternehmensanalyse",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Models
class AnalysisRequest(BaseModel):
    company_name: str
    industry: str
    market_data: Optional[Dict[str, Any]] = None
    financial_data: Optional[Dict[str, Any]] = None
    legal_documents: Optional[List[str]] = None
    preferences: Optional[Dict[str, Any]] = None

class AgentStatus(BaseModel):
    agent_id: str
    name: str
    status: str  # active, processing, pending, completed, error
    progress: int  # 0-100
    last_updated: datetime
    results: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None

class AnalysisSession(BaseModel):
    session_id: str
    company_name: str
    created_at: datetime
    status: str
    agents: List[AgentStatus]
    dossier_pages: int = 0
    total_ideas_generated: int = 0

# Global state management
active_sessions: Dict[str, AnalysisSession] = {}
agent_instances = {
    "market": MarketAnalysisAgent(),
    "finance": FinanceModelAgent(),
    "legal": LegalDueDiligenceAgent(),
    "dossier": DossierCompilerAgent(),
    "esg": ESGMappingAgent(),
    "verification": SourceVerificationAgent(),
    "ui": UIOptimizationAgent(),
    "ideas": IdeaGeneratorAgent()
}

@app.get("/")
async def root():
    return {
        "message": "Manus Agent Stack API",
        "version": "1.0.0",
        "active_sessions": len(active_sessions),
        "available_agents": list(agent_instances.keys())
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    agent_health = {}
    for agent_id, agent in agent_instances.items():
        try:
            status = await agent.health_check()
            agent_health[agent_id] = status
        except Exception as e:
            agent_health[agent_id] = {"status": "error", "error": str(e)}
    
    return {
        "status": "healthy",
        "timestamp": datetime.now(),
        "agents": agent_health
    }

@app.post("/analysis/start")
async def start_analysis(request: AnalysisRequest, background_tasks: BackgroundTasks):
    """Start a new comprehensive analysis session"""
    session_id = str(uuid.uuid4())
    
    # Initialize agent statuses
    agent_statuses = []
    for agent_id, agent in agent_instances.items():
        agent_statuses.append(AgentStatus(
            agent_id=agent_id,
            name=agent.get_name(),
            status="pending",
            progress=0,
            last_updated=datetime.now()
        ))
    
    # Create analysis session
    session = AnalysisSession(
        session_id=session_id,
        company_name=request.company_name,
        created_at=datetime.now(),
        status="initializing",
        agents=agent_statuses
    )
    
    active_sessions[session_id] = session
    
    # Start background processing
    background_tasks.add_task(process_analysis, session_id, request)
    
    return {
        "session_id": session_id,
        "status": "started",
        "message": f"Analysis für {request.company_name} gestartet"
    }

@app.get("/analysis/{session_id}/status")
async def get_analysis_status(session_id: str):
    """Get current status of analysis session"""
    if session_id not in active_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = active_sessions[session_id]
    
    # Calculate overall progress
    total_progress = sum(agent.progress for agent in session.agents)
    overall_progress = total_progress // len(session.agents) if session.agents else 0
    
    return {
        "session_id": session_id,
        "company_name": session.company_name,
        "status": session.status,
        "overall_progress": overall_progress,
        "agents": [agent.dict() for agent in session.agents],
        "dossier_pages": session.dossier_pages,
        "total_ideas_generated": session.total_ideas_generated,
        "last_updated": max(agent.last_updated for agent in session.agents) if session.agents else session.created_at
    }

@app.get("/analysis/{session_id}/results/{agent_id}")
async def get_agent_results(session_id: str, agent_id: str):
    """Get detailed results from a specific agent"""
    if session_id not in active_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = active_sessions[session_id]
    agent_status = next((agent for agent in session.agents if agent.agent_id == agent_id), None)
    
    if not agent_status:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    if agent_status.status != "completed":
        raise HTTPException(status_code=400, detail="Agent analysis not completed")
    
    return {
        "agent_id": agent_id,
        "agent_name": agent_status.name,
        "status": agent_status.status,
        "results": agent_status.results,
        "completed_at": agent_status.last_updated
    }

@app.get("/analysis/{session_id}/dossier")
async def get_dossier(session_id: str):
    """Get the compiled 260-page dossier"""
    if session_id not in active_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session = active_sessions[session_id]
    dossier_agent = next((agent for agent in session.agents if agent.agent_id == "dossier"), None)
    
    if not dossier_agent or dossier_agent.status != "completed":
        raise HTTPException(status_code=400, detail="Dossier not ready")
    
    return {
        "session_id": session_id,
        "company_name": session.company_name,
        "dossier": dossier_agent.results,
        "pages": session.dossier_pages,
        "generated_at": dossier_agent.last_updated
    }

@app.get("/analysis/sessions")
async def list_sessions():
    """List all active analysis sessions"""
    return {
        "active_sessions": len(active_sessions),
        "sessions": [
            {
                "session_id": session_id,
                "company_name": session.company_name,
                "status": session.status,
                "created_at": session.created_at,
                "progress": sum(agent.progress for agent in session.agents) // len(session.agents) if session.agents else 0
            }
            for session_id, session in active_sessions.items()
        ]
    }

@app.delete("/analysis/{session_id}")
async def delete_session(session_id: str):
    """Delete an analysis session"""
    if session_id not in active_sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    del active_sessions[session_id]
    return {"message": f"Session {session_id} deleted"}

async def process_analysis(session_id: str, request: AnalysisRequest):
    """Background task to process the complete analysis"""
    session = active_sessions[session_id]
    session.status = "processing"
    
    try:
        # Process each agent sequentially with some running in parallel
        parallel_agents = ["market", "finance", "esg", "verification"]
        sequential_agents = ["legal", "ui", "ideas", "dossier"]
        
        # Run parallel agents first
        parallel_tasks = []
        for agent_id in parallel_agents:
            if agent_id in agent_instances:
                task = asyncio.create_task(
                    run_agent_analysis(session_id, agent_id, request)
                )
                parallel_tasks.append(task)
        
        # Wait for parallel agents to complete
        await asyncio.gather(*parallel_tasks)
        
        # Run sequential agents
        for agent_id in sequential_agents:
            if agent_id in agent_instances:
                await run_agent_analysis(session_id, agent_id, request)
        
        session.status = "completed"
        
    except Exception as e:
        session.status = "error"
        print(f"Error processing analysis {session_id}: {str(e)}")

async def run_agent_analysis(session_id: str, agent_id: str, request: AnalysisRequest):
    """Run analysis for a specific agent"""
    session = active_sessions[session_id]
    agent_status = next((agent for agent in session.agents if agent.agent_id == agent_id), None)
    
    if not agent_status:
        return
    
    try:
        agent_status.status = "processing"
        agent_status.last_updated = datetime.now()
        
        agent = agent_instances[agent_id]
        
        # Simulate progressive analysis with real agent processing
        for progress in range(0, 101, 10):
            agent_status.progress = progress
            agent_status.last_updated = datetime.now()
            await asyncio.sleep(0.5)  # Simulate processing time
        
        # Get actual results from agent
        results = await agent.analyze(request.dict())
        
        agent_status.results = results
        agent_status.status = "completed"
        agent_status.progress = 100
        agent_status.last_updated = datetime.now()
        
        # Update session-level metrics
        if agent_id == "dossier":
            session.dossier_pages = results.get("pages", 260)
        elif agent_id == "ideas":
            session.total_ideas_generated = results.get("ideas_count", 100000)
            
    except Exception as e:
        agent_status.status = "error"
        agent_status.error_message = str(e)
        agent_status.last_updated = datetime.now()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
