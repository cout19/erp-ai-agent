aura-ai-agent/
├── .env
├── .env.example
├── requirements.txt
├── docker-compose.yml
├── Dockerfile
├── README.md
├── run.py
├── config/
│   ├── __init__.py
│   ├── settings.py
│   └── prompts.py
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── aura_client.py
│   │   └── token_manager.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── base_agent.py
│   │   ├── intent_agent.py
│   │   ├── query_agent.py
│   │   ├── analysis_agent.py
│   │   └── orchestrator_agent.py
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── api_tools.py
│   │   ├── data_tools.py
│   │   └── analysis_tools.py
│   ├── memory/
│   │   ├── __init__.py
│   │   ├── conversation_memory.py
│   │   └── context_manager.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── schemas.py
│   │   └── response_models.py
│   └── utils/
│       ├── __init__.py
│       ├── helpers.py
│       └── validators.py
└── tests/
    ├── __init__.py
    ├── test_agents.py
    └── test_api.py


    📝 README.md
markdown
# Aura AI Agent

Akıllı, agent-tabanlı Aura API asistanı. Kullanıcının doğal dil sorularını anlar, uygun API'leri çağırır ve anlamlı cevaplar üretir.

## 🚀 Özellikler

- 🤖 **Agent-tabanlı mimari**: Intent, Query, Analysis ve Orchestrator ajanları
- 🧠 **Doğal dil anlama**: Kullanıcı niyetini tespit etme
- 📊 **Akıllı analiz**: Verileri analiz etme ve yorumlama
- 💾 **Konuşma hafızası**: Redis ile konuşma geçmişi yönetimi
- 🔄 **Çoklu API desteği**: Birden çok API'yi tek sorguda kullanabilme
- 🐳 **Docker desteği**: Kolay dağıtım

## 📋 Gereksinimler

- Python 3.11+
- Redis
- OpenAI API Key
- PostgreSQL (opsiyonel)
- Docker (opsiyonel)

## 🛠️ Kurulum

1. **Repository'yi klonlayın:**
```bash
git clone https://github.com/yourusername/aura-ai-agent.git
cd aura-ai-agent
Sanal environment oluşturun:

bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# veya
venv\Scripts\activate  # Windows
Gereksinimleri yükleyin:

bash
pip install -r requirements.txt
.env dosyasını oluşturun:

bash
cp .env.example .env
# .env dosyasını düzenleyin
Redis'i başlatın:

bash
# Docker ile
docker run -d -p 6379:6379 redis:alpine

# veya local kurulum
redis-server
Uygulamayı başlatın:

bash
# Development modu
python run.py --mode dev

# Production modu
python run.py --mode prod

# Docker ile
python run.py --mode docker
🎯 Kullanım
API Endpoints
bash
# Chat endpoint
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Son 30 gündeki siparişlerimi göster",
    "session_id": "kullanici-123"
  }'

# Sağlık kontrolü
curl http://localhost:8000/health

# Konuşma geçmişini temizle
curl -X DELETE http://localhost:8000/chat/kullanici-123
Örnek Sorgular
python
# Stok sorgulama
"Depomda kaç adet X ürünü var?"

# Karmaşık sorgu
"Geçen ayki siparişlerimi ve ödemelerimi göster, ayrıca en çok satan ürünleri analiz et"

# Raporlama
"Bana stok durumu raporu hazırla, kritik seviyenin altındaki ürünleri vurgula"
🏗️ Mimari
text
Kullanıcı Mesajı
    ↓
[Intent Agent] - Niyet tespiti
    ↓
[Query Agent] - API sorguları oluşturma
    ↓
[API Tools] - API çağrıları
    ↓
[Analysis Agent] - Veri analizi (opsiyonel)
    ↓
[Orchestrator] - Cevap oluşturma
    ↓
Kullanıcıya Cevap
📊 Performans İpuçları
Redis'i mutlaka kullanın (konuşma hafızası için)

Production'da uvicorn workers sayısını artırın

Rate limiting ekleyin

Monitoring için Prometheus entegrasyonu yapın

🔧 Sorun Giderme
API bağlantı hatası: .env dosyasındaki API bilgilerini kontrol edin

Redis bağlantı hatası: Redis'in çalıştığından emin olun

OpenAI hatası: API key'inizi kontrol edin

📝 Lisans
MIT License

text

## 🎯 Çalıştırma Komutları

```bash
# 1. Projeyi klonla ve dizine gir
git clone <repo-url>
cd aura-ai-agent

# 2. Sanal environment oluştur
python -m venv venv
source venv/bin/activate  # Linux/Mac
# veya
venv\Scripts\activate  # Windows

# 3. Gereksinimleri yükle
pip install -r requirements.txt

# 4. .env dosyasını oluştur ve düzenle
cp .env.example .env
nano .env  # veya vim, code .env

# 5. Redis'i başlat (Docker ile)
docker run -d -p 6379:6379 --name aura-redis redis:alpine

# 6. Uygulamayı çalıştır (development)
python run.py --mode dev

# 7. Test et
curl http://localhost:8000/health

# 8. Chat örneği
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Merhaba, stok durumunu görebilir miyim?"}'
Bu sistem şu özellikleri sunar:

✅ Akıllı niyet tespiti: Kullanıcının ne istediğini anlar
✅ Çoklu API desteği: Karmaşık sorguları birden çok API ile çözer
✅ Veri analizi: Sayısal verileri analiz edip yorumlar
✅ Konuşma hafızası: Önceki konuşmaları hatırlar
✅ Modüler mimari: Kolay genişletilebilir
✅ Docker desteği: Kolay dağıtım
✅ Production-ready: FastAPI, Redis, async/await





