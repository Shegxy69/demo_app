from flask import Flask, jsonify, request
import os
# We will use boto3 later for S3/Lambda integration!

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_image():
    return jsonify({"message": "Image received. S3 integration pending!"}), 200

if __name__ == '__main__':
    # Local dev server only; production runs gunicorn (see Dockerfile CMD).
    app.run(host='0.0.0.0', port=5004)  # nosec B104
