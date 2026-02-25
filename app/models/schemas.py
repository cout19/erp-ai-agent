from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class ChatRequest(BaseModel):
    """Chat isteği modeli"""
    message: str = Field(..., description="Kullanıcı mesajı")
    session_id: Optional[str] = Field("default", description="Oturum ID'si")
    temperature: Optional[float] = Field(0.7, description="LLM sıcaklık parametresi")

class ChatResponse(BaseModel):
    """Chat yanıtı modeli"""
    response: str = Field(..., description="Asistan cevabı")
    intent: str = Field(..., description="Tespit edilen niyet")
    analysis: Optional[str] = Field(None, description="Analiz sonucu")
    session_id: str = Field(..., description="Oturum ID'si")
    timestamp: datetime = Field(default_factory=datetime.now)

class APIResult(BaseModel):
    """API sonuç modeli"""
    api_name: str
    success: bool
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    duration_ms: Optional[float] = None

class StockQuery(BaseModel):
    """Stok sorgu modeli"""
    KaynakDepoId: Optional[int] = None
    UrunKategoriId: Optional[int] = None
    UrunGrupId: Optional[int] = None
    UrunAltGrupId: Optional[int] = None
    UrunId: Optional[int] = None
    PartiNo: Optional[str] = None
    SeriNo: Optional[str] = None

class OrderQuery(BaseModel):
    """Sipariş sorgu modeli"""
    SiparisDurumu: Optional[int] = None
    BaslangicTarihi: Optional[datetime] = None
    BitisTarihi: Optional[datetime] = None
    HoldingFirmaIdList: Optional[List[int]] = None
    Search: Optional[str] = None
    Index: Optional[int] = 0
    Size: Optional[int] = 50