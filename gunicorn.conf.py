import multiprocessing
import os

# Binding to the port specified in the environment or 8000 by default
bind = "0.0.0.0:" + os.environ.get("PORT", "8000")

# Number of worker processes for handling requests
workers = multiprocessing.cpu_count() * 2 + 1

# Threads per worker
threads = 2

# Max requests before restarting a worker
max_requests = 1000
max_requests_jitter = 50

# Timeout for workers
timeout = 120

# Logging
accesslog = "-"
errorlog = "-"
loglevel = "info"
