from flask import Flask, render_template, request, jsonify
import datetime

app = Flask(__name__)

# Almacén temporal de datos
data_store = {
    "voltaje": [],
    "lumens": [],
    "distancia": [],
    "temperatura": [],
    "humedad": []
}

timestamps = []

@app.route('/update', methods=['POST'])
def update_data():
    payload = request.json
    ts = datetime.datetime.now().strftime("%H:%M:%S")
    timestamps.append(ts)

    for key in data_store.keys():
        if key in payload:
            data_store[key].append(payload[key])
    return jsonify({"status": "ok"})

@app.route('/')
def index():
    return render_template('index.html', data=data_store, timestamps=timestamps)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
