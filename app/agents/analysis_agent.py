from typing import Dict, Any, List
import pandas as pd
from config.prompts import ANALYSIS_PROMPT
from .base_agent import BaseAgent

class AnalysisAgent(BaseAgent):
    """Veri analizi ve yorumlama yapan ajan"""
    
    def __init__(self):
        super().__init__("AnalysisAgent")
    
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """API sonuçlarını analiz et"""
        
        required_fields = ["api_results", "user_query"]
        if not self._validate_input(input_data, required_fields):
            return {"error": "Geçersiz girdi", "analysis": ""}
        
        api_results = input_data["api_results"]
        user_query = input_data["user_query"]
        
        # Önce basit istatistiksel analiz yap
        statistical_analysis = self._statistical_analysis(api_results)
        
        # LLM ile derin analiz yap
        prompt = ANALYSIS_PROMPT.format(
            data=api_results,
            user_query=user_query
        )
        
        llm_analysis = await self._call_llm(prompt)
        
        # Analizleri birleştir
        full_analysis = f"{statistical_analysis}\n\n{llm_analysis}"
        
        return {
            "analysis": full_analysis,
            "statistical_insights": statistical_analysis,
            "llm_insights": llm_analysis
        }
    
    def _statistical_analysis(self, data: Dict[str, Any]) -> str:
        """Basit istatistiksel analiz"""
        try:
            insights = []
            
            # Data'yı DataFrame'e çevir
            if isinstance(data, dict) and "Data" in data:
                df = pd.DataFrame(data["Data"])
                
                # Sayısal kolonları bul
                numeric_cols = df.select_dtypes(include=['number']).columns
                
                for col in numeric_cols:
                    insights.append(f"- {col}: Ortalama={df[col].mean():.2f}, "
                                  f"Min={df[col].min()}, Max={df[col].max()}")
                
                return "İstatistiksel Özet:\n" + "\n".join(insights)
            
            return "İstatistiksel analiz yapılamadı."
            
        except Exception as e:
            self.logger.error(f"İstatistiksel analiz hatası: {str(e)}")
            return ""