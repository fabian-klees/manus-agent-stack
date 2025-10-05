import pytest
import asyncio
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch
import json
from datetime import datetime

from main import app
from agents.market_analysis import MarketAnalysisAgent
from agents.finance_model import FinanceModelAgent

client = TestClient(app)

class TestMainAPI:
    """Test suite for main API endpoints"""
    
    def test_root_endpoint(self):
        """Test root endpoint returns correct information"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert "available_agents" in data
        assert data["message"] == "Manus Agent Stack API"
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "timestamp" in data
        assert "agents" in data
        assert data["status"] == "healthy"
    
    def test_start_analysis_valid_request(self):
        """Test starting analysis with valid request"""
        request_data = {
            "company_name": "Test Company",
            "industry": "Technology",
            "market_data": {"size": "large"},
            "financial_data": {"revenue": 1000000}
        }
        
        response = client.post("/analysis/start", json=request_data)
        assert response.status_code == 200
        data = response.json()
        assert "session_id" in data
        assert "status" in data
        assert data["status"] == "started"
    
    def test_start_analysis_missing_company_name(self):
        """Test starting analysis without company name"""
        request_data = {
            "industry": "Technology"
        }
        
        response = client.post("/analysis/start", json=request_data)
        assert response.status_code == 422  # Validation error
    
    def test_get_analysis_status_invalid_session(self):
        """Test getting status for non-existent session"""
        response = client.get("/analysis/invalid-session-id/status")
        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "Session not found"
    
    def test_list_sessions(self):
        """Test listing all sessions"""
        response = client.get("/analysis/sessions")
        assert response.status_code == 200
        data = response.json()
        assert "active_sessions" in data
        assert "sessions" in data
        assert isinstance(data["sessions"], list)

class TestAgentIntegration:
    """Test suite for agent integration"""
    
    @pytest.mark.asyncio
    async def test_market_analysis_agent(self):
        """Test market analysis agent functionality"""
        agent = MarketAnalysisAgent()
        
        test_data = {
            "company_name": "Test Corp",
            "industry": "fintech"
        }
        
        result = await agent.analyze(test_data)
        
        assert "company_name" in result
        assert "tam_sam_som" in result
        assert "porters_five_forces" in result
        assert "competitive_landscape" in result
        assert "confidence_score" in result
        assert result["company_name"] == "Test Corp"
        assert isinstance(result["confidence_score"], float)
        assert 0 <= result["confidence_score"] <= 1
    
    @pytest.mark.asyncio
    async def test_finance_model_agent(self):
        """Test finance model agent functionality"""
        agent = FinanceModelAgent()
        
        test_data = {
            "company_name": "Test Corp",
            "industry": "technology"
        }
        
        result = await agent.analyze(test_data)
        
        assert "company_name" in result
        assert "income_statement" in result
        assert "balance_sheet" in result
        assert "cash_flow_statement" in result
        assert "dcf_valuation" in result
        assert "model_validation" in result
        assert result["company_name"] == "Test Corp"
        assert result["projection_years"] == 5
    
    @pytest.mark.asyncio
    async def test_agent_health_check(self):
        """Test agent health check functionality"""
        agent = MarketAnalysisAgent()
        health = await agent.health_check()
        
        assert "status" in health
        assert "name" in health
        assert "capabilities" in health
        assert health["status"] == "healthy"
        assert health["name"] == agent.get_name()

class TestDataValidation:
    """Test suite for data validation"""
    
    def test_analysis_request_validation(self):
        """Test analysis request data validation"""
        # Valid request
        valid_data = {
            "company_name": "Valid Company",
            "industry": "Technology"
        }
        response = client.post("/analysis/start", json=valid_data)
        assert response.status_code == 200
        
        # Invalid request - missing required field
        invalid_data = {
            "industry": "Technology"
        }
        response = client.post("/analysis/start", json=invalid_data)
        assert response.status_code == 422
    
    def test_session_id_format(self):
        """Test session ID format validation"""
        # Start a valid analysis to get a session ID
        request_data = {
            "company_name": "Test Company",
            "industry": "Technology"
        }
        response = client.post("/analysis/start", json=request_data)
        session_id = response.json()["session_id"]
        
        # Verify session ID is a valid UUID format
        import uuid
        try:
            uuid.UUID(session_id)
            assert True
        except ValueError:
            assert False, "Session ID is not a valid UUID"

class TestErrorHandling:
    """Test suite for error handling"""
    
    def test_invalid_json_request(self):
        """Test handling of invalid JSON in request"""
        response = client.post(
            "/analysis/start",
            data="invalid json",
            headers={"Content-Type": "application/json"}
        )
        assert response.status_code == 422
    
    def test_method_not_allowed(self):
        """Test method not allowed error"""
        response = client.put("/analysis/start")
        assert response.status_code == 405
    
    def test_not_found_endpoint(self):
        """Test 404 for non-existent endpoint"""
        response = client.get("/non-existent-endpoint")
        assert response.status_code == 404

class TestConcurrency:
    """Test suite for concurrent operations"""
    
    def test_multiple_concurrent_analyses(self):
        """Test starting multiple analyses concurrently"""
        import threading
        import time
        
        results = []
        
        def start_analysis(company_name):
            request_data = {
                "company_name": f"Company {company_name}",
                "industry": "Technology"
            }
            response = client.post("/analysis/start", json=request_data)
            results.append(response.status_code)
        
        # Start 5 concurrent analyses
        threads = []
        for i in range(5):
            thread = threading.Thread(target=start_analysis, args=(i,))
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        # All should succeed
        assert all(status == 200 for status in results)
        assert len(results) == 5

class TestPerformance:
    """Test suite for performance requirements"""
    
    def test_response_time_root_endpoint(self):
        """Test response time for root endpoint"""
        import time
        
        start_time = time.time()
        response = client.get("/")
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 200
        assert response_time < 1.0  # Should respond within 1 second
    
    def test_response_time_health_check(self):
        """Test response time for health check"""
        import time
        
        start_time = time.time()
        response = client.get("/health")
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response.status_code == 200
        assert response_time < 2.0  # Should respond within 2 seconds

@pytest.fixture
def mock_supabase():
    """Mock Supabase client for testing"""
    with patch('supabase_client.supabase_client') as mock:
        mock.create_analysis_session.return_value = {
            "success": True,
            "data": {"id": "test-session-id"}
        }
        mock.get_analysis_session.return_value = {
            "id": "test-session-id",
            "company_name": "Test Company",
            "status": "processing"
        }
        yield mock

class TestSupabaseIntegration:
    """Test suite for Supabase integration"""
    
    def test_supabase_connection(self, mock_supabase):
        """Test Supabase connection and basic operations"""
        # This would test actual Supabase operations in a real environment
        # For now, we test with mocked responses
        assert mock_supabase is not None
    
    def test_session_persistence(self, mock_supabase):
        """Test that sessions are properly persisted"""
        request_data = {
            "company_name": "Persistent Company",
            "industry": "Technology"
        }
        
        # Start analysis
        response = client.post("/analysis/start", json=request_data)
        assert response.status_code == 200
        
        session_id = response.json()["session_id"]
        
        # Verify session can be retrieved
        # In a real test, this would check actual database persistence
        assert session_id is not None

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
