from flask import Flask, request, jsonify
app = Flask(__name__)
API_TOKEN = "mysecrettoken123"

@app.before_request
def check_token():
    if request.endpoint != 'public':
        token = request.headers.get('Authorization')
        if not token or token != f"Bearer {API_TOKEN}":
            return jsonify({"error": "Unauthorized"}), 401

@app.route('/public', methods=['GET'])
def public():
    return jsonify({"message": "This is a public route"})

@app.route('/secure', methods=['GET'])
def secure():
    return jsonify({"message": "You accessed a secure route"})

if __name__ == '__main__':
    app.run(debug=True)
