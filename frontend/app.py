from flask import Flask, render_template_string
import os

app = Flask(__name__)
USERS_API = os.environ.get("USERS_API", "http://localhost:5001")
PRODUCTS_API = os.environ.get("PRODUCTS_API", "http://localhost:5002")

HTML = """
<!DOCTYPE html>
<html>
<head><title>Enterprise Store</title></head>
<body>
    <h1>Enterprise Store Frontend</h1>
    <p>Connected to Users API: {{ users_api }}</p>
    <p>Connected to Products API: {{ products_api }}</p>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML, users_api=USERS_API, products_api=PRODUCTS_API)

if __name__ == '__main__':
    # Local dev server only; production runs gunicorn (see Dockerfile CMD).
    app.run(host='0.0.0.0', port=5000)  # nosec B104
