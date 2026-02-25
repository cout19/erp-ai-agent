from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from loguru import logger
from langchain.chat_models import ChatOpenAI
from config.settings import settings

class BaseAgent(ABC):
    """Tüm ajanlar için temel sınıf"""
    
    def __init__(self, agent_name: str):
        self.agent_name = agent_name
        self.llm = ChatOpenAI(
            model=settings.OPENAI_MODEL,
            temperature=0.7,
            api_key=settings.OPENAI_API_KEY
        )
        self.logger = logger.bind(agent=agent_name)
    
    @abstractmethod
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Ana işlem metodu - alt sınıflar implement edecek"""
        pass
    
    async def _call_llm(self, prompt: str) -> str:
        """LLM çağrısı yap"""
        try:
            response = await self.llm.apredict(prompt)
            return response.strip()
        except Exception as e:
            self.logger.error(f"LLM çağrısı hatası: {str(e)}")
            return ""
    
    def _validate_input(self, input_data: Dict[str, Any], required_fields: list) -> bool:
        """Girdi validasyonu"""
        for field in required_fields:
            if field not in input_data:
                self.logger.error(f"Eksik alan: {field}")
                return False
        return True