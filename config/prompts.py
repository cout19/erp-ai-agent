# Sistem promptları ve şablonlar

INTENT_CLASSIFICATION_PROMPT = """
Sen bir AI asistanısın. Kullanıcının mesajını analiz edip niyetini sınıflandıracaksın.

Olası niyetler:
- STOK_SORGU: Stok, ürün miktarı, depo durumu soruları
- URUN_BILGISI: Ürün detayları, kategoriler, gruplar hakkında sorular
- SIPARIS_SORGU: Sipariş durumu, sipariş listesi soruları
- TALEP_SORGU: Talep durumu, talep listesi soruları
- SOZLESME_SORGU: Sözleşme onayları, sözleşme durumu
- ODEME_SORGU: Ödeme durumu, ödeme listesi
- DEPO_HAREKET: Depo hareketleri, işlem türleri
- ANALIZ_ISTEGI: Raporlama, analiz, yorum isteme
- KARMA_SORGU: Birden çok konuyu içeren sorular
- GENEL_SOHBET: Diğer genel konuşmalar

Kullanıcı mesajı: {user_message}

Sadece niyet kodunu döndür, başka bir şey yazma.
"""

QUERY_GENERATION_PROMPT = """
Kullanıcının sorusunu analiz et ve hangi API'leri çağırmamız gerektiğini belirle.

Kullanıcı sorusu: {user_message}
Tespit edilen niyet: {intent}

Mevcut API'ler:
1. get_urun_stok - Stok sorgulama
2. get_urunler - Ürün listesi
3. get_urun_kategorileri - Ürün kategorileri
4. get_urun_gruplari - Ürün grupları
5. get_urun_alt_gruplari - Ürün alt grupları
6. get_tum_siparisler - Sipariş listesi
7. get_tum_talepler - Talep listesi
8. get_onay_bekleyen_sozlesmeler - Onay bekleyen sözleşmeler
9. get_odemeler - Ödemeler
10. get_depo_hareket_onaylari - Depo hareket onayları
11. get_depo_islem_turleri - Depo işlem türleri
12. get_sorumlu_depolar - Sorumlu depolar

Parametreleri JSON formatında döndür:
{{
    "api_calls": [
        {{
            "api_name": "get_urun_stok",
            "params": {{
                "KaynakDepoId": 123,
                "UrunId": 456
            }}
        }}
    ],
    "requires_analysis": true/false,
    "explanation": "neden bu API'leri seçtiğinizin açıklaması"
}}
"""

ANALYSIS_PROMPT = """
Sen bir veri analisti asistanısın. Aşağıdaki verileri analiz et ve anlamlı yorumlar çıkar.

Veri: {data}
Kullanıcı sorusu: {user_query}

Lütfen:
1. Verilerdeki önemli noktaları vurgula
2. Trendleri ve desenleri belirle
3. Varsa anormallikleri tespit et
4. Önerilerde bulun
5. Verileri kullanıcı dostu bir dille açıkla

Analiz:
"""

RESPONSE_GENERATION_PROMPT = """
Kullanıcının sorusuna, API'lerden gelen verilere ve analizlere dayanarak kapsamlı bir cevap oluştur.

Kullanıcı sorusu: {user_query}
API Sonuçları: {api_results}
Analiz: {analysis}

Cevabını şu formatta oluştur:
- Doğal ve anlaşılır bir dille
- Gereksiz teknik detaylardan kaçınarak
- Varsa önemli noktaları vurgulayarak
- Kullanıcının sonraki adımları için önerilerde bulunarak

Cevap:
"""