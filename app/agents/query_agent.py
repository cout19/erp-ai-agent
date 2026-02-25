import json
from typing import Dict, Any, List
from config.prompts import QUERY_GENERATION_PROMPT
from app.tools.api_tools import APITools
from .base_agent import BaseAgent

class QueryAgent(BaseAgent):
    """API sorgularını oluşturan ajan"""
    
    def __init__(self):
        super().__init__("QueryAgent")
        self.api_tools = APITools()
    
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Niyete göre API sorguları oluştur"""
        
        required_fields = ["user_message", "intent"]
        if not self._validate_input(input_data, required_fields):
            return {"error": "Geçersiz girdi", "api_calls": []}
        
        user_message = input_data["user_message"]
        intent = input_data["intent"]
        
        # Basit niyet-API eşleştirmeleri
        if intent == "STOK_SORGU":
            api_calls = await self._handle_stock_query(user_message)
        elif intent == "URUN_BILGISI":
            api_calls = await self._handle_product_query(user_message)
        elif intent == "SIPARIS_SORGU":
            api_calls = await self._handle_order_query(user_message)
        elif intent == "TALEP_SORGU":
            api_calls = await self._handle_request_query(user_message)
        elif intent == "KARMA_SORGU":
            api_calls = await self._handle_complex_query(user_message)
        else:
            # LLM kullanarak karmaşık sorguları çöz
            api_calls = await self._generate_api_calls_with_llm(user_message, intent)
        
        return {
            "api_calls": api_calls,
            "requires_analysis": intent in ["ANALIZ_ISTEGI", "KARMA_SORGU"],
            "user_message": user_message
        }
    
    async def _handle_stock_query(self, message: str) -> List[Dict]:
        """Stok sorgularını işle"""
        # Basit parametre çıkarımı
        api_calls = [{
            "api_name": "get_urun_stok",
            "params": {}
        }]
        return api_calls
    
    async def _handle_product_query(self, message: str) -> List[Dict]:
        """Ürün sorgularını işle"""
        api_calls = [{
            "api_name": "get_urunler",
            "params": {}
        }]
        return api_calls
    
    async def _handle_order_query(self, message: str) -> List[Dict]:
        """Sipariş sorgularını işle"""
        api_calls = [{
            "api_name": "get_tum_siparisler",
            "params": {}
        }]
        return api_calls
    
    async def _handle_request_query(self, message: str) -> List[Dict]:
        """Talep sorgularını işle"""
        api_calls = [{
            "api_name": "get_tum_talepler",
            "params": {}
        }]
        return api_calls
    
    async def _handle_complex_query(self, message: str) -> List[Dict]:
        """Karmaşık sorguları işle - birden çok API çağrısı"""
        api_calls = [
            {"api_name": "get_urun_stok", "params": {}},
            {"api_name": "get_tum_siparisler", "params": {}},
            {"api_name": "get_tum_talepler", "params": {}}
        ]
        return api_calls
    
    async def _generate_api_calls_with_llm(self, message: str, intent: str) -> List[Dict]:
        """LLM kullanarak API çağrıları oluştur"""
        prompt = QUERY_GENERATION_PROMPT.format(
            user_message=message,
            intent=intent
        )
        
        response = await self._call_llm(prompt)
        
        try:
            # JSON yanıtını parse et
            result = json.loads(response)
            return result.get("api_calls", [])
        except:
            self.logger.error(f"LLM yanıtı parse edilemedi: {response}")
            return []