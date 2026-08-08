from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/',methods=['GET'])
def main():
    return "Welcome to the App"

@app.route('/health',methods=['GET'])
def health():
    return "App is running"

# Dictionary to store data: { "username": "password_string" }
user_store = {}

@app.route('/register', methods=['POST'])
def register():
    incoming_data = request.get_json()
    
    # Validate input presence
    if not incoming_data or 'username' not in incoming_data or 'password' not in incoming_data:
        return jsonify({"error": "Missing username or password"}), 400
        
    username = incoming_data['username']
    password = incoming_data['password']
    
    # Check if username already exists
    if username in user_store:
        return jsonify({"error": "Username already exists"}), 400
        
    # Store the password directly in plain text
    user_store[username] = password
    
    return jsonify({"message": f"User '{username}' registered successfully"}), 201


@app.route('/login', methods=['POST'])
def login():
    incoming_data = request.get_json()
    
    if not incoming_data or 'username' not in incoming_data or 'password' not in incoming_data:
        return jsonify({"error": "Missing username or password"}), 400
        
    username = incoming_data['username']
    password = incoming_data['password']
    
    # Check if user exists and password matches perfectly
    if username in user_store and user_store[username] == password:
        return jsonify({"message": "Login successful!"}), 200
    else:
        return jsonify({"error": "Invalid username or password"}), 401


# Route to see all stored data (for debugging purposes)
@app.route('/debug/users', methods=['GET'])
def get_all_users():
    return jsonify(user_store), 200

if __name__ == '__main__':
    app.run(debug=True)