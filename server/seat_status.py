import os

from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev')
socketio = SocketIO(app)

# 사용자 상태 저장
user_status = {}

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('update_status')
def handle_update_status(data):
    username = data['username']
    status = data['status']
    user_status[username] = status
    emit('status_update', {'username': username, 'status': status}, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, debug=True)
