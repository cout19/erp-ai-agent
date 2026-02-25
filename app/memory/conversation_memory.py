from typing import List, Dict, Any, Optional
import json
import redis.asyncio as redis
from datetime import datetime, timedelta
from config.settings import settings
from loguru import logger

class ConversationMemory:
    """Konuşma hafızası yönetimi"""
    
    def __init__(self):
        self.redis_client = None
        self.ttl = settings.REDIS_TTL
        
    async def _get_redis(self):
        """Redis bağlantısını al"""
        if not self.redis_client:
            self.redis_client = await redis.from_url(
                settings.REDIS_URL,
                decode_responses=True
            )
        return self.redis_client
    
    async def add_to_conversation(self, session_id: str, 
                                   user_message: str, 
                                   assistant_response: str):
        """Konuşmaya yeni mesaj ekle"""
        try:
            redis_client = await self._get_redis()
            
            # Konuşma geçmişini al
            key = f"conversation:{session_id}"
            history = await self.get_conversation(session_id)
            
            # Yeni mesajı ekle
            history.append({
                "timestamp": datetime.now().isoformat(),
                "user": user_message,
                "assistant": assistant_response
            })
            
            # Maksimum geçmişi sınırla
            if len(history) > settings.MAX_CONVERSATION_HISTORY:
                history = history[-settings.MAX_CONVERSATION_HISTORY:]
            
            # Redis'e kaydet
            await redis_client.setex(
                key,
                self.ttl,
                json.dumps(history, default=str)
            )
            
        except Exception as e:
            logger.error(f"Konuşma kaydedilemedi: {str(e)}")
    
    async def get_conversation(self, session_id: str) -> List[Dict]:
        """Konuşma geçmişini getir"""
        try:
            redis_client = await self._get_redis()
            key = f"conversation:{session_id}"
            
            data = await redis_client.get(key)
            if data:
                return json.loads(data)
            return []
            
        except Exception as e:
            logger.error(f"Konuşma alınamadı: {str(e)}")
            return []
    
    async def clear_conversation(self, session_id: str):
        """Konuşma geçmişini temizle"""
        try:
            redis_client = await self._get_redis()
            key = f"conversation:{session_id}"
            await redis_client.delete(key)
        except Exception as e:
            logger.error(f"Konuşma temizlenemedi: {str(e)}")
    
    async def get_context(self, session_id: str, last_n: int = 5) -> str:
        """Son N konuşmayı context olarak getir"""
        history = await self.get_conversation(session_id)
        
        if not history:
            return ""
        
        # Son last_n mesajı al
        recent = history[-last_n:]
        
        # Context oluştur
        context_lines = []
        for msg in recent:
            context_lines.append(f"Kullanıcı: {msg['user']}")
            context_lines.append(f"Asistan: {msg['assistant']}")
        
        return "\n".join(context_lines)