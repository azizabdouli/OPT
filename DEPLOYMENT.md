# Deployment Guide

## 🚀 Déploiement Local (Développement)

### Étapes

1. **Cloner/Naviguer au projet**
```bash
cd rag_insurance
```

2. **Créer virtualenv**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Installer dépendances**
```bash
pip install -r requirements.txt
```

4. **Configurer clé API**
```bash
export ANTHROPIC_API_KEY=sk-ant-xxxxx
```

5. **Lancer l'application**
```bash
python app.py
```

6. **Accéder**
```
http://localhost:8000
```

---

## 🐳 Déploiement Docker

### Dockerfile

Créer `Dockerfile` à la racine:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Installer dépendances système
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copier requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier code
COPY . .

# Variables d'environnement
ENV PYTHONUNBUFFERED=1
ENV ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}

# Exposer port
EXPOSE 8000

# Commande
CMD ["python", "app.py"]
```

### Docker Compose

Créer `docker-compose.yml`:

```yaml
version: '3.8'

services:
  rag-app:
    build: .
    container_name: rag_insurance_app
    ports:
      - "8000:8000"
    environment:
      ANTHROPIC_API_KEY: ${ANTHROPIC_API_KEY}
      FASTAPI_PORT: 8000
      DEBUG: "false"
    volumes:
      - ./data:/app/data
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/status"]
      interval: 30s
      timeout: 10s
      retries: 3

  # Optional: Reverse Proxy
  nginx:
    image: nginx:alpine
    container_name: rag_nginx
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
    depends_on:
      - rag-app
    restart: unless-stopped
```

### Build & Run

```bash
# Build
docker build -t rag-insurance:latest .

# Run
docker run -p 8000:8000 \
  -e ANTHROPIC_API_KEY=sk-ant-xxxxx \
  -v $(pwd)/data:/app/data \
  rag-insurance:latest

# Ou avec Docker Compose
export ANTHROPIC_API_KEY=sk-ant-xxxxx
docker-compose up -d
```

---

## ☁️ Déploiement Cloud

### AWS EC2

```bash
# 1. SSH dans instance
ssh -i key.pem ubuntu@ec2-instance

# 2. Installer dependencies
sudo apt-get update
sudo apt-get install -y python3-pip python3-venv git

# 3. Clone repo
git clone https://github.com/user/rag-insurance.git
cd rag-insurance

# 4. Setup venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 5. Configure env
export ANTHROPIC_API_KEY=sk-ant-xxxxx

# 6. Run (avec gunicorn)
pip install gunicorn
gunicorn app:app -w 4 -b 0.0.0.0:8000

# 7. Setup systemd service
sudo nano /etc/systemd/system/rag-app.service
```

Service file:
```ini
[Unit]
Description=RAG Insurance Analyzer
After=network.target

[Service]
Type=notify
User=ubuntu
WorkingDirectory=/home/ubuntu/rag-insurance
Environment="PATH=/home/ubuntu/rag-insurance/venv/bin"
Environment="ANTHROPIC_API_KEY=sk-ant-xxxxx"
ExecStart=/home/ubuntu/rag-insurance/venv/bin/gunicorn \
  app:app -w 4 -b 0.0.0.0:8000
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable rag-app
sudo systemctl start rag-app
```

### Google Cloud Run

```bash
# 1. Create Dockerfile (voir plus haut)

# 2. Configure gcloud
gcloud auth login
gcloud config set project PROJECT_ID

# 3. Build & Push
gcloud builds submit --tag gcr.io/PROJECT_ID/rag-insurance

# 4. Deploy
gcloud run deploy rag-insurance \
  --image gcr.io/PROJECT_ID/rag-insurance \
  --platform managed \
  --region us-central1 \
  --set-env-vars ANTHROPIC_API_KEY=sk-ant-xxxxx \
  --allow-unauthenticated
```

### Heroku

```bash
# 1. Login
heroku login

# 2. Create Procfile
echo "web: gunicorn app:app" > Procfile

# 3. Create requirements.txt (déjà fait)

# 4. Create app
heroku create rag-insurance

# 5. Set env
heroku config:set ANTHROPIC_API_KEY=sk-ant-xxxxx

# 6. Deploy
git push heroku main
```

---

## 🔒 Production Configuration

### HTTPS Setup (Nginx + Certbot)

```bash
# 1. Installer Certbot
sudo apt-get install certbot python3-certbot-nginx

# 2. Obtenir certificat
sudo certbot certonly --standalone -d yourdomain.com

# 3. Nginx config
sudo nano /etc/nginx/sites-available/rag-app
```

Config Nginx:
```nginx
server {
    listen 80;
    server_name yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;
    
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### Environment Variables (Production)

Créer `.env.production`:
```
ANTHROPIC_API_KEY=sk-ant-xxxxx
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000
DEBUG=False
CORS_ORIGINS=https://yourdomain.com
MAX_FILE_SIZE_MB=50
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_PERIOD=3600
```

### Logging & Monitoring

```python
# app.py
import logging
from pythonjsonlogger import jsonlogger

# Setup logging
logHandler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter()
logHandler.setFormatter(formatter)
logger = logging.getLogger()
logger.addHandler(logHandler)
logger.setLevel(logging.INFO)

# Log requests
from fastapi.middleware import logging as fastapi_logging
app.add_middleware(fastapi_logging.LoggingMiddleware)
```

---

## 📊 Scaling Considerations

### Multi-Worker

```bash
# Gunicorn avec workers
gunicorn app:app -w 8 -b 0.0.0.0:8000

# Ou avec uvicorn
uvicorn app:app --host 0.0.0.0 --port 8000 --workers 4
```

### Load Balancing

```nginx
upstream rag_app {
    server 127.0.0.1:8000;
    server 127.0.0.1:8001;
    server 127.0.0.1:8002;
    server 127.0.0.1:8003;
}

server {
    listen 80;
    location / {
        proxy_pass http://rag_app;
    }
}
```

### Caching

```python
from fastapi_cache2 import FastAPICache2
from fastapi_cache2.backends.redis import RedisBackend
from redis import asyncio as aioredis

@app.on_event("startup")
async def startup():
    redis = aioredis.from_url("redis://localhost")
    FastAPICache2.init(RedisBackend(redis), prefix="fastapi-cache")

@app.get("/cached-endpoint")
@cached(expire=300)
async def cached_endpoint():
    return {"message": "Cached"}
```

---

## ✅ Pre-Deployment Checklist

- [ ] Code review complète
- [ ] Tests passent (pytest)
- [ ] Security scan (safety, bandit)
- [ ] Performance test (<3s queries)
- [ ] Memory profiling
- [ ] API key configurée (production key)
- [ ] Database backups configured
- [ ] Monitoring setup
- [ ] Error handling tested
- [ ] Rate limiting configured
- [ ] HTTPS/SSL certificate ready
- [ ] DNS configured
- [ ] Health check endpoint working
- [ ] Documentation updated
- [ ] Rollback plan ready

---

## 📈 Post-Deployment

### Monitoring

```bash
# Health check
curl https://yourdomain.com/status

# Performance logs
tail -f /var/log/rag-app/app.log

# Memory usage
ps aux | grep gunicorn
free -h
```

### Updates

```bash
# Update code
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
systemctl restart rag-app
```

### Backups

```bash
# Backup FAISS index
tar -czf faiss_backup_$(date +%Y%m%d).tar.gz data/index/

# Backup PDFs
tar -czf pdfs_backup_$(date +%Y%m%d).tar.gz data/uploads/
```

---

**Version**: 1.0.0
**Dernière mise à jour**: Avril 2024
