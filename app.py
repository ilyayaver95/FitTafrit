from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
import os
import socket

app = Flask(__name__)

DATA_FILE = 'training_data.json'

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"weeks": []}
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/trainer')
def trainer():
    data = load_data()
    return render_template('trainer.html', data=data)

@app.route('/trainer/save', methods=['POST'])
def save_program():
    data = request.json
    save_data(data)
    return jsonify({"status": "success"})

@app.route('/client')
def client():
    data = load_data()
    return render_template('client.html', data=data)

@app.route('/client/save', methods=['POST'])
def save_client_progress():
    data = request.json
    save_data(data)
    return jsonify({"status": "success"})

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        # Doesn't need to be reachable
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
        s.close()
    except Exception:
        IP = '127.0.0.1'
    return IP

if __name__ == '__main__':
    local_ip = get_local_ip()
    print(f"\n --- ACCESS INSTRUCTIONS ---")
    print(f" * To access from this computer: http://127.0.0.1:5000")
    print(f" * To access from your PHONE (same Wi-Fi): http://{local_ip}:5000")
    print(f" ---------------------------\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
