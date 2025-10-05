from flask import Flask, request, jsonify
app = Flask(__name__)
@app.route('/add-user', methods=['POST'])
def add_user():
    data = request.get_json()
    return jsonify({
        "message": "User added successfully",
        "user": data
    })

if __name__ == '__main__':
    app.run(debug=True)
