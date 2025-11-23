# Docker Quick Reference

## 🚀 Quick Start

```bash
# 1. Set up environment variables
cp .env.docker .env
# Edit .env with your API keys

# 2. Start the application
docker-compose up -d

# 3. Access at http://localhost
```

## 📋 Common Commands

| Action | Command |
|--------|---------|
| **Start** | `docker-compose up -d` |
| **Stop** | `docker-compose down` |
| **Restart** | `docker-compose restart` |
| **View logs** | `docker-compose logs -f` |
| **Rebuild** | `docker-compose up -d --build` |
| **Check status** | `docker-compose ps` |
| **Remove all** | `docker-compose down -v` |

## 🔍 Troubleshooting

### View logs for specific service
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Restart a specific service
```bash
docker-compose restart backend
docker-compose restart frontend
```

### Check if backend is healthy
```bash
curl http://localhost:8000/health
```

### Access container shell
```bash
docker-compose exec backend sh
docker-compose exec frontend sh
```

## 🌐 Access Points

- **Frontend**: http://localhost
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **From other devices**: http://YOUR_MINI_PC_IP

## 🔧 Configuration

### Change ports
Edit `docker-compose.yml`:
```yaml
ports:
  - "NEW_PORT:80"    # Frontend
  - "NEW_PORT:8000"  # Backend
```

### Update API credentials
Edit `.env` file and restart:
```bash
docker-compose restart
```

## 💾 Database

Database is stored in `reddit_analysis.db` in the project root.

### Reset database
```bash
docker-compose down
rm reddit_analysis.db
docker-compose up -d
```

### Backup database
```bash
cp reddit_analysis.db reddit_analysis.db.backup
```

## 📊 Monitoring

### Resource usage
```bash
docker stats
```

### Container details
```bash
docker-compose ps
docker inspect reddit-analysis-backend
docker inspect reddit-analysis-frontend
```

## 🔄 Updates

### Update application code
```bash
git pull  # or download new code
docker-compose up -d --build
```

### Update Docker images
```bash
docker-compose pull
docker-compose up -d
```

## 🛑 Complete Cleanup

Remove everything (containers, images, volumes):
```bash
docker-compose down -v --rmi all
```

## 🐛 Debug Mode

Run in foreground to see real-time logs:
```bash
docker-compose up
```

Stop with `Ctrl+C`
