# Adelheid - Deployment Guide

Complete guide for deploying Adelheid to production at https://adelheid.newsforge.app

## Prerequisites

- Docker & Docker Compose installed
- Domain configured (adelheid.newsforge.app)
- SSL certificate (Let's Encrypt recommended)
- LLM Provider API keys (OpenAI, Claude, or Ollama setup)

## Quick Deploy with Docker

### 1. Clone and Configure

```bash
# Clone repository
git clone https://github.com/Guiraud/Adelheid.git
cd Adelheid

# Copy environment file
cp backend/.env.example .env

# Edit configuration
nano .env
```

### 2. Configure Environment Variables

Edit `.env` file:

```bash
# LLM Provider (choose one)
LLM_PROVIDER=openai

# OpenAI Configuration
OPENAI_API_KEY=sk-your-actual-key
OPENAI_MODEL=gpt-4-turbo-preview

# CORS Configuration
ALLOWED_ORIGINS=https://adelheid.newsforge.app,http://localhost:3000

# Rate Limiting
RATE_LIMIT_PER_MINUTE=10
RATE_LIMIT_PER_HOUR=100

# Cache
CACHE_DIR=cache

# Environment
ENVIRONMENT=production
```

### 3. Build and Run

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f
```

### 4. Verify Deployment

```bash
# Check backend health
curl http://localhost:8000/health

# Check frontend
curl http://localhost:80
```

## Production Setup with Reverse Proxy

### Nginx Reverse Proxy Configuration

Create `/etc/nginx/sites-available/adelheid`:

```nginx
# Redirect HTTP to HTTPS
server {
    listen 80;
    server_name adelheid.newsforge.app;
    return 301 https://$server_name$request_uri;
}

# HTTPS Server
server {
    listen 443 ssl http2;
    server_name adelheid.newsforge.app;

    # SSL Configuration
    ssl_certificate /etc/letsencrypt/live/adelheid.newsforge.app/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/adelheid.newsforge.app/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    # Security Headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;

    # Frontend
    location / {
        proxy_pass http://localhost:80;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
    }

    # Backend API
    location /api/ {
        proxy_pass http://localhost:8000/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 120s;
        proxy_connect_timeout 120s;

        # Rate limiting
        limit_req zone=api burst=20 nodelay;
    }
}

# Rate limit zone
limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;
```

Enable the site:
```bash
sudo ln -s /etc/nginx/sites-available/adelheid /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### SSL with Let's Encrypt

```bash
# Install certbot
sudo apt-get install certbot python3-certbot-nginx

# Obtain certificate
sudo certbot --nginx -d adelheid.newsforge.app

# Auto-renewal (already set up by certbot)
sudo certbot renew --dry-run
```

## Environment-Specific Configuration

### Production (.env)

```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-prod-key
OPENAI_MODEL=gpt-4-turbo-preview
ALLOWED_ORIGINS=https://adelheid.newsforge.app
RATE_LIMIT_PER_MINUTE=10
RATE_LIMIT_PER_HOUR=100
CACHE_DIR=/app/cache
ENVIRONMENT=production
```

### Staging (.env.staging)

```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-test-key
OPENAI_MODEL=gpt-3.5-turbo
ALLOWED_ORIGINS=https://staging.adelheid.newsforge.app,http://localhost:3000
RATE_LIMIT_PER_MINUTE=50
RATE_LIMIT_PER_HOUR=500
ENVIRONMENT=staging
```

### Local Development (.env.local)

```bash
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
RATE_LIMIT_PER_MINUTE=100
RATE_LIMIT_PER_HOUR=1000
ENVIRONMENT=development
```

## Monitoring & Maintenance

### Health Checks

```bash
# Backend health
curl https://adelheid.newsforge.app/api/health

# Cache stats
curl https://adelheid.newsforge.app/api/health | jq '.cache_stats'

# Rate limit status
curl https://adelheid.newsforge.app/api/rate-limit
```

### Logs

```bash
# View all logs
docker-compose logs -f

# Backend only
docker-compose logs -f backend

# Frontend only
docker-compose logs -f frontend

# Last 100 lines
docker-compose logs --tail=100
```

### Cache Management

```bash
# Clear cache
docker-compose exec backend python -c "from app.cache import AnalysisCache; c = AnalysisCache(); print(f'Cleared {c.clear_all()} entries')"

# Clear expired only
docker-compose exec backend python -c "from app.cache import AnalysisCache; c = AnalysisCache(); print(f'Cleared {c.clear_expired()} entries')"

# Get cache stats
docker-compose exec backend python -c "from app.cache import AnalysisCache; import json; c = AnalysisCache(); print(json.dumps(c.get_stats(), indent=2))"
```

### Updates & Rollback

```bash
# Pull latest changes
git pull origin main

# Rebuild
docker-compose build

# Deploy with zero downtime
docker-compose up -d --no-deps --build backend
docker-compose up -d --no-deps --build frontend

# Rollback to previous version
git checkout <previous-commit>
docker-compose up -d --build
```

## Performance Optimization

### Backend

1. **Use cache aggressively** - Set `TTL_HOURS=24` for cache
2. **Choose right LLM**:
   - High traffic: GPT-3.5-turbo (cheaper, faster)
   - High quality: GPT-4-turbo
   - Free: Ollama with Llama 3.1
3. **Rate limiting**: Adjust based on your API quota

### Frontend

1. **CDN**: Use Cloudflare or similar for static assets
2. **Compression**: Enable gzip/brotli in nginx
3. **Caching**: Configure browser caching headers

### Database (Future)

When adding persistence:
- Use PostgreSQL for production
- Regular backups
- Connection pooling

## Security Checklist

- [ ] SSL/TLS configured (HTTPS only)
- [ ] CORS properly configured (no wildcards in production)
- [ ] Rate limiting enabled
- [ ] Security headers set (CSP, HSTS, etc.)
- [ ] API keys in environment variables (never in code)
- [ ] Docker containers run as non-root users
- [ ] Regular security updates
- [ ] Firewall configured (only ports 80, 443, 22 open)
- [ ] Failed2ban or similar for SSH protection
- [ ] Regular backups

## Backup Strategy

### Automated Backups

Create `/opt/adelheid/backup.sh`:

```bash
#!/bin/bash
BACKUP_DIR="/backup/adelheid"
DATE=$(date +%Y%m%d_%H%M%S)

# Backup cache
docker cp adelheid-backend:/app/cache "$BACKUP_DIR/cache_$DATE"

# Backup environment
cp /opt/adelheid/.env "$BACKUP_DIR/env_$DATE"

# Cleanup old backups (keep last 30 days)
find "$BACKUP_DIR" -type d -mtime +30 -exec rm -rf {} +
```

Add to crontab:
```bash
0 2 * * * /opt/adelheid/backup.sh
```

## Cost Estimation

### API Costs (OpenAI GPT-4)

- Average text: 500 words ≈ 650 tokens
- Cost per analysis: ~$0.02-0.05
- With 80% cache hit rate: ~$0.004-0.01 per analysis
- 1000 analyses/month: $4-10 with caching

### Server Costs

- **Small VPS** (2 vCPU, 4GB RAM): $10-20/month
- **Medium VPS** (4 vCPU, 8GB RAM): $40-80/month
- **Large VPS** (8 vCPU, 16GB RAM): $80-160/month

### Free Tier Option

Use Ollama for completely free operation:
- Requires more CPU/RAM (8GB+ for Llama 3.1 8B)
- No API costs
- Complete privacy

## Troubleshooting

### Backend won't start

```bash
# Check logs
docker-compose logs backend

# Common issues:
# 1. Missing API key
grep OPENAI_API_KEY .env

# 2. Port already in use
sudo lsof -i :8000

# 3. Permission issues
sudo chown -R 1000:1000 backend/cache
```

### Frontend 502 Bad Gateway

```bash
# Check backend is running
docker-compose ps

# Check nginx config
sudo nginx -t

# Restart services
docker-compose restart
```

### High API Costs

```bash
# Check cache hit rate
curl https://adelheid.newsforge.app/api/health

# Increase cache TTL
# Edit .env: CACHE_TTL_HOURS=48

# Reduce rate limits
# Edit .env: RATE_LIMIT_PER_HOUR=50
```

## Support

- GitHub Issues: https://github.com/Guiraud/Adelheid/issues
- Documentation: https://adelheid.newsforge.app/docs
- Email: mehdi.guiraud@gmail.com

---

## Post-Deployment Checklist

After deployment, verify:

- [ ] Homepage loads (https://adelheid.newsforge.app)
- [ ] Examples work
- [ ] Analysis completes successfully
- [ ] Export functions work (JSON/TXT)
- [ ] API docs accessible (/docs)
- [ ] Health endpoint responds
- [ ] Rate limiting works
- [ ] HTTPS enforced
- [ ] No console errors
- [ ] Mobile responsive
- [ ] All providers available
- [ ] Cache working (second request faster)

**Congratulations! Adelheid is now deployed! 🎉**
