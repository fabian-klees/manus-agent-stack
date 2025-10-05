from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from datetime import datetime
import asyncio
import json
import logging

class BaseAgent(ABC):
    """Basis-Klasse für alle Manus-Agenten"""
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
        self.logger = logging.getLogger(f"manus.{name}")
        self.status = "initialized"
        self.last_analysis = None
        self.capabilities = []
        
    def get_name(self) -> str:
        """Gibt den Namen des Agenten zurück"""
        return self.name
    
    def get_description(self) -> str:
        """Gibt die Beschreibung des Agenten zurück"""
        return self.description
    
    def get_capabilities(self) -> List[str]:
        """Gibt die Fähigkeiten des Agenten zurück"""
        return self.capabilities
    
    async def health_check(self) -> Dict[str, Any]:
        """Überprüft den Gesundheitsstatus des Agenten"""
        return {
            "status": "healthy",
            "name": self.name,
            "last_analysis": self.last_analysis,
            "capabilities": self.capabilities
        }
    
    @abstractmethod
    async def analyze(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Führt die Hauptanalyse des Agenten durch
        
        Args:
            data: Eingabedaten für die Analyse
            
        Returns:
            Dict mit Analyseergebnissen
        """
        pass
    
    async def validate_input(self, data: Dict[str, Any]) -> bool:
        """
        Validiert die Eingabedaten
        
        Args:
            data: Zu validierende Daten
            
        Returns:
            True wenn gültig, False sonst
        """
        return True
    
    async def preprocess_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Vorverarbeitung der Eingabedaten
        
        Args:
            data: Rohdaten
            
        Returns:
            Vorverarbeitete Daten
        """
        return data
    
    async def postprocess_results(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Nachverarbeitung der Ergebnisse
        
        Args:
            results: Rohergebnisse
            
        Returns:
            Nachverarbeitete Ergebnisse
        """
        return results
    
    def log_analysis(self, data: Dict[str, Any], results: Dict[str, Any]):
        """Protokolliert eine Analyse"""
        self.last_analysis = {
            "timestamp": datetime.now(),
            "input_size": len(str(data)),
            "output_size": len(str(results)),
            "status": "completed"
        }
        self.logger.info(f"Analysis completed for {self.name}")
    
    async def get_evidence_sources(self) -> List[Dict[str, Any]]:
        """
        Gibt die Evidenzquellen für die letzte Analyse zurück
        
        Returns:
            Liste von Quellenreferenzen
        """
        return []
    
    async def get_confidence_score(self) -> float:
        """
        Gibt den Vertrauensgrad der letzten Analyse zurück
        
        Returns:
            Vertrauensgrad zwischen 0.0 und 1.0
        """
        return 0.95  # Default hoher Vertrauensgrad
    
    async def export_results(self, format: str = "json") -> str:
        """
        Exportiert die Ergebnisse in verschiedenen Formaten
        
        Args:
            format: Ausgabeformat (json, csv, xlsx, pdf)
            
        Returns:
            Pfad zur exportierten Datei
        """
        if not self.last_analysis:
            raise ValueError("No analysis results available")
        
        # Implementierung je nach Format
        return f"/tmp/{self.name}_results.{format}"
