from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/alertmanager', methods=['POST'])
def receive_alert():
    alert = request.get_json()
    print("Received Alert:")
    print(alert)
    return jsonify(status="success"), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
