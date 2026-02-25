#!/usr/bin/env python3
"""
Aura AI Agent Başlatma Scripti
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path

def check_environment():
    """Ortam değişkenlerini kontrol et"""
    required_vars = [
        "AURA_API_BASE_URL",
        "CURRENT_USER_ID",
        "HOLDING_FIRMA_ID",
        "CURRENT_HOLDING_FIRMA_ID",
        "CURRENT_USER_API_KEY",
        "OPENAI_API_KEY"
    ]
    
    missing = []
    for var in required_vars:
        if not os.getenv(var):
            missing.append(var)
    
    if missing:
        print("❌ Eksik ortam değişkenleri:")
        for var in missing:
            print(f"   - {var}")
        print("\nLütfen .env dosyasını oluşturun veya ortam değişkenlerini ayarlayın.")
        return False
    
    return True

def check_docker():
    """Docker'ın kurulu olup olmadığını kontrol et"""
    try:
        subprocess.run(["docker", "--version"], capture_output=True, check=True)
        return True
    except:
        return False

def main():
    parser = argparse.ArgumentParser(description="Aura AI Agent Başlatıcı")
    parser.add_argument("--mode", choices=["dev", "prod", "docker"], default="dev",
                       help="Çalışma modu (dev: local, prod: production, docker: container)")
    parser.add_argument("--host", default="0.0.0.0", help="Sunucu host")
    parser.add_argument("--port", type=int, default=8000, help="Sunucu port")
    
    args = parser.parse_args()
    
    print("🤖 Aura AI Agent Başlatılıyor...")
    print("=" * 50)
    
    if args.mode == "docker":
        if not check_docker():
            print("❌ Docker bulunamadı. Lütfen Docker'ı yükleyin.")
            sys.exit(1)
        
        print("🐳 Docker modunda başlatılıyor...")
        subprocess.run(["docker-compose", "up", "--build"])
        
    elif args.mode == "prod":
        print("🚀 Production modunda başlatılıyor...")
        
        if not check_environment():
            sys.exit(1)
        
        # Uvicorn ile production
        cmd = [
            "uvicorn",
            "app.main:app",
            "--host", args.host,
            "--port", str(args.port),
            "--workers", "4",
            "--loop", "uvloop",
            "--http", "httptools"
        ]
        subprocess.run(cmd)
        
    else:  # dev mode
        print("🔧 Development modunda başlatılıyor...")
        
        if not check_environment():
            sys.exit(1)
        
        # Redis'i kontrol et
        try:
            import redis
            r = redis.Redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379"))
            r.ping()
            print("✅ Redis bağlantısı başarılı")
        except:
            print("⚠️ Redis bağlantısı yapılamadı. Lütfen Redis'i başlatın:")
            print("   docker run -d -p 6379:6379 redis:alpine")
        
        # Uvicorn ile development
        cmd = [
            "uvicorn",
            "app.main:app",
            "--host", args.host,
            "--port", str(args.port),
            "--reload",
            "--log-level", "debug"
        ]
        subprocess.run(cmd)

if __name__ == "__main__":
    main()