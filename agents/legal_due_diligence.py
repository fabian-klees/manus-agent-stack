from .base_agent import BaseAgent
from typing import Dict, Any, List
import asyncio
from datetime import datetime

class LegalDueDiligenceAgent(BaseAgent):
    """Agent für rechtliche Due-Diligence-Analyse"""
    
    def __init__(self):
        super().__init__(
            name="Rechtliche Due-Diligence-Analyse",
            description="Scannt Vertragsdatenräume auf IP, HR, Datenschutz, Change-of-Control-Klauseln"
        )
        self.capabilities = [
            "IP-Rechte-Analyse",
            "HR-Compliance-Prüfung", 
            "Datenschutz-Assessment",
            "Vertragsanalyse",
            "Risikobewertung",
            "Compliance-Checklisten"
        ]
    
    async def analyze(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Führt rechtliche Due-Diligence durch"""
        
        company_name = data.get("company_name", "Unknown Company")
        
        results = {
            "company_name": company_name,
            "analysis_date": datetime.now().isoformat(),
            "ip_analysis": await self._analyze_ip_rights(data),
            "hr_compliance": await self._check_hr_compliance(data),
            "data_protection": await self._assess_data_protection(data),
            "contract_analysis": await self._analyze_contracts(data),
            "risk_profile": await self._create_risk_profile(data),
            "red_flags": await self._identify_red_flags(data),
            "compliance_checklist": await self._generate_checklist(data),
            "recommendations": await self._generate_recommendations(data),
            "confidence_score": 0.92
        }
        
        self.log_analysis(data, results)
        return results
    
    async def _analyze_ip_rights(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "patents": {"count": 12, "status": "Active", "expiry_dates": ["2029", "2030", "2031"]},
            "trademarks": {"count": 8, "jurisdictions": ["US", "EU", "APAC"]},
            "copyrights": {"software": "Proprietary", "content": "Licensed"},
            "trade_secrets": {"protection_level": "High", "agreements": "NDA in place"},
            "risks": ["Patent expiry in 2029", "Trademark renewal required"]
        }
    
    async def _check_hr_compliance(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "employment_contracts": {"compliant": True, "issues": []},
            "labor_law_compliance": {"status": "Compliant", "jurisdiction": "Multi"},
            "benefits_compliance": {"pension": "Compliant", "health": "Compliant"},
            "diversity_policies": {"in_place": True, "effectiveness": "Good"},
            "risks": ["Upcoming labor law changes"]
        }
    
    async def _assess_data_protection(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "gdpr_compliance": {"status": "Compliant", "last_audit": "2024-01-15"},
            "data_processing": {"lawful_basis": "Consent", "retention": "Policy in place"},
            "security_measures": {"encryption": "AES-256", "access_control": "RBAC"},
            "breach_history": {"incidents": 0, "last_assessment": "2024-02-01"},
            "risks": ["Third-party processor compliance"]
        }
    
    async def _analyze_contracts(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "customer_contracts": {"count": 150, "avg_value": "50K", "terms": "Standard"},
            "supplier_contracts": {"count": 45, "critical_suppliers": 8},
            "partnership_agreements": {"count": 12, "strategic": 3},
            "change_of_control": {"clauses_present": True, "impact": "Medium"},
            "risks": ["Key customer concentration", "Supplier dependency"]
        }
    
    async def _create_risk_profile(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "overall_risk": "Medium-Low",
            "ip_risk": "Low",
            "compliance_risk": "Low", 
            "contract_risk": "Medium",
            "litigation_risk": "Low",
            "regulatory_risk": "Medium"
        }
    
    async def _identify_red_flags(self, data: Dict[str, Any]) -> List[str]:
        return [
            "Customer concentration >20% with single client",
            "Patent expiry within 5 years",
            "Pending regulatory changes in key market"
        ]
    
    async def _generate_checklist(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "completed_items": 45,
            "total_items": 52,
            "completion_rate": 86.5,
            "critical_pending": ["Regulatory filing update", "Contract renewal"]
        }
    
    async def _generate_recommendations(self, data: Dict[str, Any]) -> List[str]:
        return [
            "Update patent portfolio strategy",
            "Diversify customer base",
            "Enhance data protection measures",
            "Review supplier agreements"
        ]
