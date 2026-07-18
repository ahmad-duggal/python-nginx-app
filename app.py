import os
import platform
import time
import logging
from datetime import datetime
from flask import Flask, render_template, jsonify, request
import psutil
from werkzeug.middleware.proxy_fix import ProxyFix
# Initialize Flask app
app = Flask(__name__)

app.wsgi_app = ProxyFix(app.wsgi_app, x_prefix=1)

# Load config
app.config.from_object('config.settings.Config')

# Setup logging
if not os.path.exists('logs'):
    os.makedirs('logs')

logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
)

@app.before_request
def log_request_info():
    app.logger.info(f"Request: {request.method} {request.url}")

# Define start time for uptime calculation
START_TIME = time.time()

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/health')
def health():
    import flask
    uptime_seconds = int(time.time() - START_TIME)
    
    return jsonify({
        "status": "healthy",
        "hostname": platform.node(),
        "environment": app.config.get('FLASK_ENV', 'unknown'),
        "timestamp": datetime.now().isoformat(),
        "uptime": f"{uptime_seconds}s"
    })

@app.route('/api/server-info')
def server_info():
    import flask
    uptime_seconds = int(time.time() - START_TIME)
    
    # Calculate uptime string
    hours, remainder = divmod(uptime_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    uptime_str = f"{hours}h {minutes}m {seconds}s"
    
    # Memory usage
    memory = psutil.virtual_memory()
    memory_usage = f"{memory.percent}% ({memory.used // (1024*1024)}MB / {memory.total // (1024*1024)}MB)"
    
    try:
        current_user = os.getlogin()
    except Exception:
        # Fallback if getlogin fails in some environments (like docker)
        try:
            import pwd
            current_user = pwd.getpwuid(os.getuid())[0]
        except Exception:
            current_user = "unknown"

    return jsonify({
        "hostname": platform.node(),
        "operating_system": f"{platform.system()} {platform.release()}",
        "python_version": platform.python_version(),
        "flask_version": flask.__version__,
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "current_user": current_user,
        "cpu_count": psutil.cpu_count(logical=True),
        "memory_usage": memory_usage,
        "process_id": os.getpid(),
        "uptime": uptime_str
    })

# Error handlers
@app.errorhandler(404)
def page_not_found(e):
    app.logger.error(f"Page not found: {request.url}")
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    app.logger.error(f"Server error: {e}")
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=app.config['PORT'])
