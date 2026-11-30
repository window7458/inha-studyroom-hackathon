from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import string
import threading

app = Flask(__name__)
CORS(app)

pins = {}

def generate_pin():
    return ''.join(random.choices(string.digits, k=6))

def update_pin():
    for building in pins.keys():
        pins[building] = generate_pin()
    threading.Timer(300, update_pin).start()  # 5분마다 핀 갱신

@app.route('/show_pin/<building>', methods=['GET'])
def show_pin(building):
    pin = generate_pin()
    pins[building] = pin
    print(f"The current PIN for {building} is {pin}")
    return jsonify({"building": building, "pin": pin})

@app.route('/validate_pin', methods=['POST'])
def validate_pin():
    data = request.get_json()
    building = data.get('building')
    pin = data.get('pin')
    if pins.get(building) == pin:
        return jsonify({"message": "Valid PIN", "status": "success"})
    else:
        return jsonify({"message": "Invalid PIN", "status": "failure"})

if __name__ == '__main__':
    update_pin()
    app.run(debug=True)
