# Import Libraries
from Sentiment_Analysis import analyze_sentiment
from flask import Flask, request, jsonify
import os
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity


# Flask Application
app = Flask(__name__)

# Set the secret key for JWT
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY')
JWTManager(app)

# Users
users = {
    "Ali": {
        "password": "1357",
        "Sentiment_subscribed": True
    },

    "Mustafa": {
        "password": "2468",
        "Sentiment_subscribed": False
    }
}


# Login Route
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = users.get(username)
    if user and (user['password'] == password):
        access_token = create_access_token(identity=username)
        return jsonify(access_token=access_token)
    else:
        return jsonify({'error': 'Invalid username or password'})


# Analyze Route
@app.route('/analyze', methods=['POST'])
@jwt_required()

def analyze():

    current_user = get_jwt_identity()

    if users[current_user]['Sentiment_subscribed'] == True:
        data = request.get_json()
        text = data.get('text', '')
        if not text:
            return jsonify({'error': 'No text provided'})

        sentiment_result = analyze_sentiment(text)
        return jsonify(sentiment_result)
    else:
        return jsonify({'error': 'Service is not subscribed'})


# Run the Flask application
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

