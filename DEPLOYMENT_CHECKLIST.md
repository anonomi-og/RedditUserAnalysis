# 🚀 Mini PC Deployment Checklist

Use this checklist to deploy your Reddit User Analysis application on your mini PC.

## Pre-Deployment

- [ ] **Mini PC is ready**
  - [ ] Operating system installed and updated
  - [ ] Network connection configured
  - [ ] SSH access set up (if deploying remotely)
  - [ ] Know the mini PC's local IP address

- [ ] **Docker is installed**
  - [ ] Docker Engine installed
  - [ ] Docker Compose installed
  - [ ] Docker service is running
  - [ ] Test with: `docker --version` and `docker-compose --version`

- [ ] **API Credentials obtained**
  - [ ] Reddit Client ID
  - [ ] Reddit Client Secret
  - [ ] OpenAI API Key
  - [ ] Credentials are valid and tested

## Deployment Steps

- [ ] **1. Transfer project files to mini PC**
  - [ ] Clone from git repository, OR
  - [ ] Copy files via SCP/SFTP, OR
  - [ ] Use USB drive to transfer

- [ ] **2. Navigate to project directory**
  ```bash
  cd /path/to/RedditUserAnalysis
  ```

- [ ] **3. Set up environment variables**
  - [ ] Copy template: `cp .env.docker .env`
  - [ ] Edit .env file: `nano .env` (or your preferred editor)
  - [ ] Add REDDIT_CLIENT_ID
  - [ ] Add REDDIT_CLIENT_SECRET
  - [ ] Add REDDIT_USER_AGENT
  - [ ] Add OPENAI_API_KEY
  - [ ] Save and close

- [ ] **4. Build and start containers**
  ```bash
  docker-compose up -d --build
  ```

- [ ] **5. Verify containers are running**
  ```bash
  docker-compose ps
  ```
  - [ ] Both containers show "Up" status
  - [ ] No error messages

- [ ] **6. Check logs for errors**
  ```bash
  docker-compose logs
  ```
  - [ ] No critical errors in backend logs
  - [ ] No critical errors in frontend logs

- [ ] **7. Test backend health**
  ```bash
  curl http://localhost:8000/health
  ```
  - [ ] Returns `{"status":"ok"}`

- [ ] **8. Test frontend access**
  - [ ] Open browser to `http://localhost`
  - [ ] Page loads successfully
  - [ ] No console errors (F12 developer tools)

- [ ] **9. Test full functionality**
  - [ ] Enter a Reddit username
  - [ ] Click "Analyze"
  - [ ] Analysis completes successfully
  - [ ] Dashboard displays data correctly
  - [ ] All visualizations render properly

## Network Access Setup

- [ ] **10. Test local network access**
  - [ ] From another device, navigate to `http://MINI_PC_IP`
  - [ ] Application loads successfully
  - [ ] Can perform analysis from remote device

- [ ] **11. Configure firewall (if needed)**
  - [ ] Allow incoming connections on port 80
  - [ ] Allow incoming connections on port 8000 (if needed)
  - [ ] Test access after firewall configuration

## Optional: Advanced Configuration

- [ ] **Set up custom domain (optional)**
  - [ ] Configure DNS or local hosts file
  - [ ] Update docker-compose.yml with custom domain
  - [ ] Rebuild frontend with new API URL

- [ ] **Set up HTTPS (optional)**
  - [ ] Install Caddy or nginx reverse proxy
  - [ ] Obtain SSL certificate (Let's Encrypt)
  - [ ] Configure reverse proxy
  - [ ] Update firewall for port 443

- [ ] **Configure resource limits (optional)**
  - [ ] Add CPU limits to docker-compose.yml
  - [ ] Add memory limits to docker-compose.yml
  - [ ] Test performance with limits

- [ ] **Set up monitoring (optional)**
  - [ ] Install monitoring tool (Portainer, etc.)
  - [ ] Configure alerts for container failures
  - [ ] Set up log aggregation

## Post-Deployment

- [ ] **12. Document your setup**
  - [ ] Note mini PC IP address
  - [ ] Note any custom ports used
  - [ ] Note any firewall rules added
  - [ ] Save backup of .env file (securely!)

- [ ] **13. Create database backup**
  ```bash
  cp reddit_analysis.db reddit_analysis.db.backup
  ```

- [ ] **14. Test auto-restart**
  - [ ] Restart mini PC
  - [ ] Verify containers start automatically
  - [ ] Verify application is accessible after restart

- [ ] **15. Share access information**
  - [ ] Provide URL to users: `http://MINI_PC_IP`
  - [ ] Create user guide if needed
  - [ ] Document any access restrictions

## Maintenance Checklist

### Weekly
- [ ] Check container status: `docker-compose ps`
- [ ] Review logs for errors: `docker-compose logs --tail=100`
- [ ] Check disk space: `df -h`

### Monthly
- [ ] Backup database: `cp reddit_analysis.db reddit_analysis.db.$(date +%Y%m%d)`
- [ ] Update Docker images: `docker-compose pull && docker-compose up -d`
- [ ] Review and rotate logs if needed

### As Needed
- [ ] Update application code
- [ ] Rebuild containers: `docker-compose up -d --build`
- [ ] Update API credentials in .env
- [ ] Scale resources if performance issues

## Troubleshooting Reference

If you encounter issues, refer to:
- 📖 [DOCKER_SETUP.md](DOCKER_SETUP.md) - Detailed troubleshooting
- 📋 [DOCKER_QUICK_REFERENCE.md](DOCKER_QUICK_REFERENCE.md) - Common commands
- 📝 [DOCKER_SUMMARY.md](DOCKER_SUMMARY.md) - Architecture overview

## Quick Commands Reference

```bash
# Start application
docker-compose up -d

# Stop application
docker-compose down

# View logs
docker-compose logs -f

# Restart application
docker-compose restart

# Rebuild after code changes
docker-compose up -d --build

# Check status
docker-compose ps

# Check resource usage
docker stats
```

## Success Criteria

✅ Your deployment is successful when:
1. Both containers are running (`docker-compose ps` shows "Up")
2. Backend health check returns OK (`curl http://localhost:8000/health`)
3. Frontend loads in browser (`http://localhost`)
4. Can successfully analyze a Reddit user
5. Application is accessible from other devices on network
6. Containers restart automatically after mini PC reboot

---

**Congratulations!** 🎉 Your Reddit User Analysis application is now running on your mini PC!
