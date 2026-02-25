import json
from typing import Dict, Any
from config.prompts import INTENT_CLASSIFICATION_PROMPT
from .base_agent import BaseAgent

class IntentAgent(BaseAgent):
    """Kullanıcı niyetini tespit eden ajan"""
    
    def __init__(self):
        super().__init__("IntentAgent")
    
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Kullanıcı mesajından niyeti tespit et"""
        
        if not self._validate_input(input_data, ["user_message"]):
            return {"error": "Geçersiz girdi", "intent": "GENEL_SOHBET"}
        
        user_message = input_data["user_message"]
        
        # Prompt'u hazırla
        prompt = INTENT_CLASSIFICATION_PROMPT.format(user_message=user_message)
        
        # LLM'den niyet tespiti yap
        intent_response = await self._call_llm(prompt)
        
        # Geçerli niyetleri kontrol et
        valid_intents = [
            "STOK_SORGU", "URUN_BILGISI", "SIPARIS_SORGU", "TALEP_SORGU",
            "SOZLESME_SORGU", "ODEME_SORGU", "DEPO_HAREKET", "ANALIZ_ISTEGI",
            "KARMA_SORGU", "GENEL_SOHBET"
        ]
        
        intent = intent_response if intent_response in valid_intents else "GENEL_SOHBET"
        
        self.logger.info(f"Tespit edilen niyet: {intent}")
        
        return {
            "intent": intent,
            "original_message": user_message,
            "confidence": 0.85  # Basit bir güven skoru
        }