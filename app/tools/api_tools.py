from typing import Dict, Any, Optional
from app.api.aura_client import AuraClient
from loguru import logger

class APITools:
    """API araçları - AuraClient'ı sarmalar"""
    
    def __init__(self):
        self.client = AuraClient()
    
    async def call_api(self, api_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """API çağrısı yap"""
        
        api_methods = {
            "get_urun_stok": self.client.get_urun_stok,
            "get_urunler": self.client.get_urunler,
            "get_urun_kategorileri": self.client.get_urun_kategorileri,
            "get_urun_gruplari": self.client.get_urun_gruplari,
            "get_urun_alt_gruplari": self.client.get_urun_alt_gruplari,
            "get_urun_alt_grup_kategorileri": self.client.get_urun_alt_grup_kategorileri,
            "get_tum_siparisler": self.client.get_tum_siparisler,
            "get_tum_talepler": self.client.get_tum_talepler,
            "get_onay_bekleyen_sozlesmeler": self.client.get_onay_bekleyen_sozlesmeler,
            "get_odemeler": self.client.get_odemeler,
            "get_depo_hareket_onaylari": self.client.get_depo_hareket_onaylari,
            "get_depo_islem_turleri": self.client.get_depo_islem_turleri,
            "get_sorumlu_depolar": self.client.get_sorumlu_depolar,
            "get_kdv_listesi": self.client.get_kdv_listesi,
            "get_para_birimleri": self.client.get_para_birimleri,
            "get_urun_birimleri": self.client.get_urun_birimleri,
            "get_urun_turleri": self.client.get_urun_turleri
        }
        
        if api_name not in api_methods:
            logger.error(f"Bilinmeyen API: {api_name}")
            return {"error": f"API bulunamadı: {api_name}"}
        
        try:
            # Parametreleri temizle - None değerleri kaldır
            clean_params = {k: v for k, v in params.items() if v not in (None, "", 0)}
            
            # API metodunu çağır
            method = api_methods[api_name]
            result = await method(**clean_params)
            
            return result
            
        except Exception as e:
            logger.error(f"API çağrısı hatası {api_name}: {str(e)}")
            return {"error": str(e), "api_name": api_name}
    
    async def batch_call(self, api_calls: list) -> Dict[str, Any]:
        """Toplu API çağrısı yap"""
        results = {}
        
        for call in api_calls:
            api_name = call.get("api_name")
            params = call.get("params", {})
            
            result = await self.call_api(api_name, params)
            results[api_name] = result
        
        return results