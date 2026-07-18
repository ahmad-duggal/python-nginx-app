# Production-Ready DevOps Flask Application

A complete, production-ready Flask web application built to demonstrate modern Python development and DevOps best practices. The project features a responsive dark-themed dashboard, real-time server telemetrics, and a fully containerized deployment pipeline.

![Screenshots Placeholder](https://via.placeholder.com/1200x600.png?text=DevOps+Portfolio+App+Screenshot)

## Features

- **Python & Flask Backend:** Scalable and lightweight routing.
- **Real-Time Dashboard:** Dynamic server statistics (CPU, Memory, Uptime, OS) using `psutil`.
- **Modern UI:** Custom CSS with dark mode, glassmorphism, flexbox, grid, and scroll animations.
- **Production Grade:** Gunicorn WSGI server and Nginx reverse proxy configurations included.
- **Docker Ready:** Complete `Dockerfile` and `docker-compose.yml` for isolated deployment.
- **Logging & Error Handling:** Comprehensive request logging and custom 404/500 pages.

## Folder Structure

```
python-nginx-app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── gunicorn.conf.py       # Gunicorn production configuration
├── Dockerfile             # Docker container definition
├── docker-compose.yml     # Multi-container setup (Flask + Nginx)
├── .env.example           # Example environment variables
├── .gitignore             # Git ignore rules
├── README.md              # Project documentation
├── config/
│   └── settings.py        # Application configuration
├── nginx/
│   └── app.conf           # Nginx reverse proxy configuration
├── templates/             # Jinja2 HTML templates
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── contact.html
│   ├── 404.html
│   └── 500.html
└── static/                # Static assets
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## Installation & Local Development

### 1. Clone & Navigate
```bash
git clone <repository-url>
cd python-nginx-app
```

### 2. Virtual Environment Setup
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configuration
```bash
cp .env.example .env
# Edit .env with your specific settings
```

### 5. Run Flask Locally
```bash
python app.py
```
Visit `http://localhost:8000`

## Deployment Guides

### Gunicorn Deployment (Ubuntu / Local)
To run the application using Gunicorn directly:
```bash
gunicorn --workers 3 --bind 127.0.0.1:8000 app:app
```
*Note: Gunicorn configuration is automatically loaded from `gunicorn.conf.py`.*

### Docker Deployment
The easiest way to deploy the full stack (Nginx + Gunicorn + Flask):
```bash
docker compose up --build -d
```
The application will be available on port 80.

### Nginx Deployment (Ubuntu Manual)
If you prefer not to use Docker for Nginx:
1. Install Nginx: `sudo apt install nginx`
2. Copy the Nginx config: `sudo cp nginx/app.conf /etc/nginx/sites-available/python-app`
3. Enable the site: `sudo ln -s /etc/nginx/sites-available/python-app /etc/nginx/sites-enabled/`
4. Test configuration: `sudo nginx -t`
5. Restart Nginx: `sudo systemctl restart nginx`

## API Documentation

### `GET /health`
Returns application health status.
```json
{
    "status": "healthy",
    "hostname": "server-name",
    "environment": "production",
    "timestamp": "2023-10-25T12:00:00",
    "uptime": "120s"
}
```

### `GET /api/server-info`
Returns detailed server telemetry for the dashboard.
```json
{
    "hostname": "server-name",
    "operating_system": "Linux 5.15.0",
    "python_version": "3.12.0",
    "flask_version": "3.0.3",
    "current_time": "2023-10-25 12:00:00",
    "current_user": "appuser",
    "cpu_count": 4,
    "memory_usage": "45.2% (900MB / 2000MB)",
    "process_id": 1234,
    "uptime": "2h 15m 30s"
}
```

## Troubleshooting
- **Port 8000 already in use:** Modify the `PORT` variable in your `.env` file or change the port mapping in `docker-compose.yml`.
- **Missing dependencies:** Ensure you have activated your virtual environment before running `pip install -r requirements.txt`.
- **No data on dashboard:** Ensure `psutil` installed correctly. On some Linux distributions, it requires Python development headers (`python3-dev`).

## Future Improvements
- Implement CI/CD pipeline using GitHub Actions.
- Add unit and integration tests using `pytest`.
- Configure Let's Encrypt SSL/TLS certificates in Nginx.
- Setup Prometheus/Grafana monitoring endpoints.
