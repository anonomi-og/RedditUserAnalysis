# Running Reddit User Analysis in Docker

This guide will help you run the Reddit User Analysis application in Docker containers on your mini PC.

## Prerequisites

1. **Docker** and **Docker Compose** installed on your mini PC
   - [Install Docker](https://docs.docker.com/engine/install/)
   - Docker Compose is included with Docker Desktop, or install separately on Linux

2. **Environment Variables** - Your Reddit and OpenAI API credentials

## Quick Start

### 1. Set Up Environment Variables

Copy the `.env.docker` file to `.env` in the project root:

```bash
cp .env.docker .env
```

Edit the `.env` file and add your actual API credentials:

```env
REDDIT_CLIENT_ID=your_actual_reddit_client_id
REDDIT_CLIENT_SECRET=your_actual_reddit_client_secret
REDDIT_USER_AGENT=RedditUserAnalysisTool/1.0
OPENAI_API_KEY=your_actual_openai_api_key
```

### 2. Build and Run the Containers

From the project root directory, run:

```bash
docker-compose up -d
```

This will:
- Build the backend (FastAPI) container
- Build the frontend (React) container
- Start both services in the background
- Create a shared network for communication
- Persist the database on your host machine

### 3. Access the Application

- **Frontend**: Open your browser to `http://localhost` (or `http://your-mini-pc-ip`)
- **Backend API**: Available at `http://localhost:8000`
- **API Docs**: Visit `http://localhost:8000/docs` for interactive API documentation

### 4. Access from Other Devices on Your Network

To access the application from other devices on your local network:

1. Find your mini PC's local IP address:
   - **Windows**: `ipconfig` (look for IPv4 Address)
   - **Linux/Mac**: `ip addr` or `ifconfig`

2. Access from other devices using: `http://YOUR_MINI_PC_IP`

## Docker Commands

### View Running Containers
```bash
docker-compose ps
```

### View Logs
```bash
# All services
docker-compose logs -f

# Backend only
docker-compose logs -f backend

# Frontend only
docker-compose logs -f frontend
```

### Stop the Application
```bash
docker-compose down
```

### Rebuild After Code Changes
```bash
docker-compose up -d --build
```

### Remove Everything (including volumes)
```bash
docker-compose down -v
```

## Configuration

### Change Ports

Edit `docker-compose.yml` to change the exposed ports:

```yaml
services:
  backend:
    ports:
      - "8000:8000"  # Change first number for different host port
  
  frontend:
    ports:
      - "80:80"      # Change first number for different host port
```

### Use a Different API URL

If you need to access the backend from a different hostname or IP, update the `API_URL` build argument in `docker-compose.yml`:

```yaml
frontend:
  build:
    args:
      API_URL: http://your-mini-pc-ip:8000
```

Then rebuild:
```bash
docker-compose up -d --build frontend
```

## Troubleshooting

### Backend Container Fails to Start

Check the logs:
```bash
docker-compose logs backend
```

Common issues:
- Missing or invalid environment variables in `.env`
- Port 8000 already in use

### Frontend Can't Connect to Backend

1. Check that both containers are running:
   ```bash
   docker-compose ps
   ```

2. Verify the backend is healthy:
   ```bash
   curl http://localhost:8000/health
   ```

3. Check browser console for CORS errors

### Database Issues

The database is persisted in `reddit_analysis.db` in the project root. If you need to reset it:

```bash
docker-compose down
rm reddit_analysis.db
docker-compose up -d
```

## Resource Management

### Check Resource Usage
```bash
docker stats
```

### Limit Container Resources

Add resource limits to `docker-compose.yml`:

```yaml
services:
  backend:
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 512M
```

## Auto-Start on Boot

To make the containers start automatically when your mini PC boots:

```bash
docker-compose up -d --restart unless-stopped
```

Or add to each service in `docker-compose.yml`:
```yaml
services:
  backend:
    restart: unless-stopped
```

(This is already configured in your docker-compose.yml)

## Updating the Application

1. Pull latest code changes
2. Rebuild and restart:
   ```bash
   docker-compose up -d --build
   ```

## Security Notes

- The current setup allows CORS from all origins. For production, restrict this in `backend/main.py`
- Consider using HTTPS with a reverse proxy (nginx, Traefik, Caddy) for production
- Keep your `.env` file secure and never commit it to version control
- Regularly update Docker images for security patches

## Advanced: Using a Reverse Proxy

For a more production-ready setup with HTTPS, consider adding a reverse proxy like Caddy or nginx in front of your services.

Example with Caddy (add to docker-compose.yml):

```yaml
services:
  caddy:
    image: caddy:latest
    ports:
      - "443:443"
      - "80:80"
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile
      - caddy_data:/data
      - caddy_config:/config
    depends_on:
      - frontend
      - backend

volumes:
  caddy_data:
  caddy_config:
```

Create a `Caddyfile`:
```
your-domain.com {
    reverse_proxy frontend:80
}

your-domain.com/api/* {
    reverse_proxy backend:8000
}
```
