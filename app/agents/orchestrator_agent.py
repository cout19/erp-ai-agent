from typing import Dict, Any, List
from loguru import logger
from .intent_agent import IntentAgent
from .query_agent import QueryAgent
from .analysis_agent import AnalysisAgent
from app.tools.api_tools import APITools
from app.memory.conversation_memory import ConversationMemory
from config.prompts import RESPONSE_GENERATION_PROMPT
from .base_agent import BaseAgent

class OrchestratorAgent(BaseAgent):
    """Tüm ajanları koordine eden ana orchestrator"""
    
    def __init__(self):
        super().__init__("Orchestrator")
        self.intent_agent = IntentAgent()
        self.query_agent = QueryAgent()
        self.analysis_agent = AnalysisAgent()
        self.api_tools = APITools()
        self.memory = ConversationMemory()
    
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Ana işlem akışı"""
        
        user_message = input_data.get("message", "")
        session_id = input_data.get("session_id", "default")
        
        # 1. Konuşma geçmişini al
        conversation_history = await self.memory.get_conversation(session_id)
        
        # 2. Kullanıcı niyetini tespit et
        intent_result = await self.intent_agent.process({
            "user_message": user_message,
            "history": conversation_history
        })
        
        if "error" in intent_result:
            return self._create_error_response("Niyet tespit edilemedi")
        
        # 3. API sorgularını oluştur
        query_result = await self.query_agent.process({
            "user_message": user_message,
            "intent": intent_result["intent"]
        })
        
        # 4. API çağrılarını yap
        api_results = await self._execute_api_calls(query_result["api_calls"])
        
        # 5. Gerekiyorsa analiz yap
        analysis = ""
        if query_result.get("requires_analysis", False):
            analysis_result = await self.analysis_agent.process({
                "api_results": api_results,
                "user_query": user_message
            })
            analysis = analysis_result.get("analysis", "")
        
        # 6. Cevap oluştur
        response = await self._generate_response(
            user_message,
            api_results,
            analysis,
            intent_result["intent"]
        )
        
        # 7. Konuşmayı hafızaya kaydet
        await self.memory.add_to_conversation(
            session_id,
            user_message,
            response
        )
        
        return {
            "response": response,
            "intent": intent_result["intent"],
            "api_calls": query_result["api_calls"],
            "analysis": analysis,
            "session_id": session_id
        }
    
    async def _execute_api_calls(self, api_calls: List[Dict]) -> Dict[str, Any]:
        """API çağrılarını çalıştır"""
        results = {}
        
        for call in api_calls:
            api_name = call["api_name"]
            params = call.get("params", {})
            
            try:
                result = await self.api_tools.call_api(api_name, params)
                results[api_name] = result
            except Exception as e:
                logger.error(f"API çağrısı hatası {api_name}: {str(e)}")
                results[api_name] = {"error": str(e)}
        
        return results
    
    async def _generate_response(self, user_query: str, api_results: Dict, 
                                analysis: str, intent: str) -> str:
        """Kullanıcıya cevap oluştur"""
        
        prompt = RESPONSE_GENERATION_PROMPT.format(
            user_query=user_query,
            api_results=api_results,
            analysis=analysis
        )
        
        response = await self._call_llm(prompt)
        
        if not response:
            # Fallback response
            response = self._create_fallback_response(api_results, intent)
        
        return response
    
    def _create_fallback_response(self, api_results: Dict, intent: str) -> str:
        """LLM çalışmazsa basit cevap oluştur"""
        if intent == "STOK_SORGU" and "get_urun_stok" in api_results:
            data = api_results["get_urun_stok"].get("Data", [])
            return f"Toplam {len(data)} ürün stoğu bulundu."
        elif intent == "SIPARIS_SORGU" and "get_tum_siparisler" in api_results:
            data = api_results["get_tum_siparisler"].get("Data", [])
            return f"Toplam {len(data)} sipariş bulundu."
        else:
            return "Üzgünüm, şu anda cevap oluşturamıyorum. Lütfen daha sonra tekrar deneyin."
    
    def _create_error_response(self, message: str) -> Dict:
        """Hata cevabı oluştur"""
        return {
            "response": f"Bir hata oluştu: {message}",
            "error": message,
            "intent": "ERROR"
        }