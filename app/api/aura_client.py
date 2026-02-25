# Orijinal aura_client.py dosyanızın güncellenmiş hali
# Sadece ufak düzeltmeler yapıldı

import httpx
from typing import Dict, Any, List, Optional
from config.settings import settings
from app.api.token_manager import TokenManager
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class AuraClient:
    def __init__(self):
        self.base_url = settings.AURA_API_BASE_URL
        self.token_manager = TokenManager()
        self.current_user_id = settings.CURRENT_USER_ID
        self.holding_firma_id = settings.HOLDING_FIRMA_ID
        self.current_holding_firma_id = settings.CURRENT_HOLDING_FIRMA_ID
        self.current_user_api_key = settings.CURRENT_USER_API_KEY
    
    async def _get_headers(self) -> Dict[str, str]:
        """API istekleri için headers oluştur."""
        token = await self.token_manager.get_token()
        return {
            "accept": "text/plain",
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "ApiKey": self.current_user_api_key
        }
    
    async def _make_request(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """API'ye istek yap."""
        try:
            headers = await self._get_headers()
            
            # Ortak alanları ekle (eksikse)
            if "CurrentUserId" not in data:
                data["CurrentUserId"] = self.current_user_id
            if "CurrentUserApiKey" not in data:
                data["CurrentUserApiKey"] = self.current_user_api_key
            if "CurrentHoldingFirmaId" not in data:
                data["CurrentHoldingFirmaId"] = self.current_holding_firma_id
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}{endpoint}",
                    headers=headers,
                    json=data,
                    timeout=30.0
                )
                
                if response.status_code == 200:
                    return response.json()
                elif response.status_code == 401:
                    # Token expired, yeni token al ve tekrar dene
                    await self.token_manager._fetch_new_token()
                    return await self._make_request(endpoint, data)
                else:
                    logger.error(f"API hatası {endpoint}: {response.status_code} - {response.text}")
                    return {"HataKodu": response.status_code, "HataMesaji": [response.text]}
                    
        except Exception as e:
            logger.error(f"İstek hatası {endpoint}: {str(e)}")
            return {"HataKodu": -1, "HataMesaji": [str(e)]}
    
    # Diğer metodlar aynen devam...
    # (get_depo_islem_turleri, get_sorumlu_depolar, vb.)