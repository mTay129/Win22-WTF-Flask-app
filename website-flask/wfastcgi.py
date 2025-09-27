# wfastcgi.py for IIS + Flask debugging

import os
import sys
import traceback

# Log that wfastcgi.py is loaded
with open(r"C:\inetpub\wwwroot\website-flask\wfastcgi_test.log", "a") as f:
    f.write("wfastcgi.py loaded\n")

# Log environment variables
with open(r"C:\inetpub\wwwroot\website-flask\fcgi_env.log", "a") as f:
    for k, v in os.environ.items():
        f.write(f"{k}={v}\n")

# Try to import your Flask app and log the result
try:
    from app import app  # Adjust if your app is named differently
    with open(r"C:\inetpub\wwwroot\website-flask\wfastcgi_test.log", "a") as f:
        f.write("app imported successfully\n")
except Exception as e:
    with open(r"C:\inetpub\wwwroot\website-flask\wfastcgi_test.log", "a") as f:
        f.write(f"Failed to import app: {e}\n")
        f.write(traceback.format_exc())
    raise