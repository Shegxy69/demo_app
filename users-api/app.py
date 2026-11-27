from flask import Flask, jsonify
import os, psycopg2

app = Flask(__name__)
DB_HOST = os.environ.get("DB_HOST")
DB_USER = os.environ.get("DB_USER")
DB_PASS = os.environ.get("DB_PASS")

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify([{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}])

if __name__ == '__main__':
    # Local dev server only; production runs gunicorn (see Dockerfile CMD).
    app.run(host='0.0.0.0', port=5001)  # nosec B104
