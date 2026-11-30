from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# 사용자 상태 저장
user_status = {}

@app.route('/update_status', methods=['POST'])
def update_status():
    data = request.json
    username = data['username']
    status = data['status']
    user_status[username] = status
    return jsonify({'username': username, 'status': status})

@app.route('/status', methods=['GET'])
def get_status():
    return jsonify(user_status)

def handler(event, context):
    from serverless_wsgi import handle_request
    return handle_request(app, event, context)
