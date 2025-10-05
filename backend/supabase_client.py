import os
from supabase import create_client, Client
from typing import Dict, Any, List, Optional
import asyncio
import json
from datetime import datetime

class SupabaseClient:
    """Supabase client for Manus Agent Stack"""
    
    def __init__(self):
        self.url = os.getenv("SUPABASE_URL", "https://your-project.supabase.co")
        self.key = os.getenv("SUPABASE_ANON_KEY", "your-anon-key")
        self.service_key = os.getenv("SUPABASE_SERVICE_KEY", "your-service-key")
        
        # Create client with service key for backend operations
        self.client: Client = create_client(self.url, self.service_key)
    
    async def create_company(self, company_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new company record"""
        try:
            result = self.client.table("companies").insert(company_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def get_company(self, company_id: str) -> Optional[Dict[str, Any]]:
        """Get company by ID"""
        try:
            result = self.client.table("companies").select("*").eq("id", company_id).execute()
            return result.data[0] if result.data else None
        except Exception as e:
            print(f"Error getting company: {e}")
            return None
    
    async def create_analysis_session(self, session_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new analysis session"""
        try:
            result = self.client.table("analysis_sessions").insert(session_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def update_analysis_session(self, session_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Update analysis session"""
        try:
            result = self.client.table("analysis_sessions").update(updates).eq("id", session_id).execute()
            return {"success": True, "data": result.data[0] if result.data else None}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def get_analysis_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get analysis session by ID"""
        try:
            result = self.client.table("analysis_sessions").select("*").eq("id", session_id).execute()
            return result.data[0] if result.data else None
        except Exception as e:
            print(f"Error getting analysis session: {e}")
            return None
    
    async def create_agent_execution(self, execution_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create agent execution record"""
        try:
            result = self.client.table("agent_executions").insert(execution_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def update_agent_execution(self, execution_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Update agent execution"""
        try:
            result = self.client.table("agent_executions").update(updates).eq("id", execution_id).execute()
            return {"success": True, "data": result.data[0] if result.data else None}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def get_session_executions(self, session_id: str) -> List[Dict[str, Any]]:
        """Get all agent executions for a session"""
        try:
            result = self.client.table("agent_executions").select("*").eq("session_id", session_id).execute()
            return result.data
        except Exception as e:
            print(f"Error getting session executions: {e}")
            return []
    
    async def save_market_analysis(self, analysis_data: Dict[str, Any]) -> Dict[str, Any]:
        """Save market analysis results"""
        try:
            result = self.client.table("market_analysis").insert(analysis_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def save_financial_model(self, model_data: Dict[str, Any]) -> Dict[str, Any]:
        """Save financial model results"""
        try:
            result = self.client.table("financial_models").insert(model_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def save_legal_due_diligence(self, legal_data: Dict[str, Any]) -> Dict[str, Any]:
        """Save legal due diligence results"""
        try:
            result = self.client.table("legal_due_diligence").insert(legal_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def save_esg_assessment(self, esg_data: Dict[str, Any]) -> Dict[str, Any]:
        """Save ESG assessment results"""
        try:
            result = self.client.table("esg_assessments").insert(esg_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def save_source_verification(self, verification_data: Dict[str, Any]) -> Dict[str, Any]:
        """Save source verification results"""
        try:
            result = self.client.table("source_verifications").insert(verification_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def save_ui_optimization(self, ui_data: Dict[str, Any]) -> Dict[str, Any]:
        """Save UI optimization results"""
        try:
            result = self.client.table("ui_optimizations").insert(ui_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def save_business_ideas(self, ideas_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Save business ideas in batch"""
        try:
            result = self.client.table("business_ideas").insert(ideas_data).execute()
            return {"success": True, "data": result.data}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def save_dossier(self, dossier_data: Dict[str, Any]) -> Dict[str, Any]:
        """Save compiled dossier"""
        try:
            result = self.client.table("dossiers").insert(dossier_data).execute()
            return {"success": True, "data": result.data[0]}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def get_user_sessions(self, user_id: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Get analysis sessions for a user"""
        try:
            result = (self.client.table("analysis_sessions")
                     .select("*, companies(name, industry)")
                     .eq("created_by", user_id)
                     .order("created_at", desc=True)
                     .limit(limit)
                     .execute())
            return result.data
        except Exception as e:
            print(f"Error getting user sessions: {e}")
            return []
    
    async def get_session_summary(self, session_id: str) -> Dict[str, Any]:
        """Get comprehensive session summary"""
        try:
            # Get session info
            session = await self.get_analysis_session(session_id)
            if not session:
                return {"error": "Session not found"}
            
            # Get agent executions
            executions = await self.get_session_executions(session_id)
            
            # Get dossier info
            dossier_result = self.client.table("dossiers").select("*").eq("session_id", session_id).execute()
            dossier = dossier_result.data[0] if dossier_result.data else None
            
            # Get business ideas count
            ideas_result = self.client.table("business_ideas").select("id").in_("execution_id", [e["id"] for e in executions]).execute()
            ideas_count = len(ideas_result.data)
            
            return {
                "session": session,
                "executions": executions,
                "dossier": dossier,
                "ideas_count": ideas_count,
                "completion_rate": len([e for e in executions if e["status"] == "completed"]) / len(executions) * 100 if executions else 0
            }
        except Exception as e:
            return {"error": str(e)}
    
    async def get_daily_idea_stats(self, date: str = None) -> Dict[str, Any]:
        """Get daily idea generation statistics"""
        try:
            if not date:
                date = datetime.now().strftime("%Y-%m-%d")
            
            # Use the database function
            result = self.client.rpc("get_daily_idea_stats", {"target_date": date}).execute()
            return result.data[0] if result.data else {}
        except Exception as e:
            return {"error": str(e)}
    
    async def search_business_ideas(self, 
                                   category: str = None, 
                                   maslow_level: str = None,
                                   min_score: float = None,
                                   limit: int = 100) -> List[Dict[str, Any]]:
        """Search business ideas with filters"""
        try:
            query = self.client.table("business_ideas").select("*")
            
            if category:
                query = query.eq("category", category)
            if maslow_level:
                query = query.eq("maslow_level", maslow_level)
            if min_score:
                query = query.gte("idea_score", min_score)
            
            result = query.order("idea_score", desc=True).limit(limit).execute()
            return result.data
        except Exception as e:
            print(f"Error searching business ideas: {e}")
            return []
    
    async def get_analytics_dashboard_data(self, user_id: str = None) -> Dict[str, Any]:
        """Get data for analytics dashboard"""
        try:
            # Session statistics
            sessions_query = self.client.table("analysis_sessions").select("status, created_at")
            if user_id:
                sessions_query = sessions_query.eq("created_by", user_id)
            sessions_result = sessions_query.execute()
            
            # Agent execution statistics
            executions_result = self.client.table("agent_executions").select("agent_type, status, execution_time_seconds").execute()
            
            # Ideas statistics
            ideas_result = self.client.table("business_ideas").select("category, maslow_level, idea_score, created_at").execute()
            
            return {
                "sessions": sessions_result.data,
                "executions": executions_result.data,
                "ideas": ideas_result.data,
                "generated_at": datetime.now().isoformat()
            }
        except Exception as e:
            return {"error": str(e)}
    
    async def log_api_usage(self, usage_data: Dict[str, Any]) -> None:
        """Log API usage for analytics"""
        try:
            self.client.table("api_usage").insert(usage_data).execute()
        except Exception as e:
            print(f"Error logging API usage: {e}")

# Global instance
supabase_client = SupabaseClient()
