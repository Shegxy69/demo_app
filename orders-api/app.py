from flask import Flask, jsonify, request
import os, psycopg2

app = Flask(__name__)
DB_HOST = os.environ.get("DB_HOST")

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.json
    return jsonify({"message": "Order created", "order_id": 999, "data": data}), 201

if __name__ == '__main__':
    # Local dev server only; production runs gunicorn (see Dockerfile CMD).
    app.run(host='0.0.0.0', port=5003)  # nosec B104
