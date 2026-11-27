from flask import Flask, jsonify
import os, psycopg2

app = Flask(__name__)
DB_HOST = os.environ.get("DB_HOST")

@app.route('/products', methods=['GET'])
def get_products():
    return jsonify([{"id": 101, "name": "Laptop", "price": 1200}, {"id": 102, "name": "Phone", "price": 800}])

if __name__ == '__main__':
    # Local dev server only; production runs gunicorn (see Dockerfile CMD).
    app.run(host='0.0.0.0', port=5002)  # nosec B104
