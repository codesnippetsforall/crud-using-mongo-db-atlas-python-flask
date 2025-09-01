# Import necessary libraries
from pymongo import MongoClient
import json
from flask import Flask, jsonify, request
from bson import ObjectId
from urllib.parse import quote_plus

# URL-encode the username and password
username = quote_plus('ccodingguru')
password = quote_plus('guru@1234')

# MongoDB connection URI
uri = f"mongodb+srv://{username}:{password}@mymongoatlascluster.o8enp.mongodb.net/"

# Create a MongoDB client
client = MongoClient(uri)

# Access the database
db = client["sample_mflix"]

# Access collections
users_collection = db["users"]

print("Connected to MongoDB Atlas!")

# CRUD Operations

def create_user(user):
    """Insert a new user into the users collection."""
    return users_collection.insert_one(user)


def get_users(query=None):
    """Retrieve users from the users collection. Convert ObjectId to string for JSON serialization."""
    users = list(users_collection.find(query))
    for user in users:
        user['_id'] = str(user['_id'])
    return users


def update_user(user_id, update_data):
    """Update an existing user in the users collection."""
    return users_collection.update_one({'_id': user_id}, {'$set': update_data})


def delete_user(user_id):
    """Delete a user from the users collection."""
    return users_collection.delete_one({'_id': user_id})

# Export data to JSON file
def export_data_to_json():
    """Export users data to a JSON file."""
    users = get_users()
    
    with open('users.json', 'w') as users_file:
        json.dump(users, users_file, default=str)

    print("Data exported to users.json")

# Call the export function
export_data_to_json()

# Initialize Flask app
app = Flask(__name__)

@app.route('/users', methods=['POST'])
def add_user():
    """API endpoint to add a new user."""
    user = request.json
    result = create_user(user)
    return jsonify({'_id': str(result.inserted_id)})

@app.route('/users', methods=['GET'])
def list_users():
    """API endpoint to list all users."""
    users = get_users()
    return jsonify(users)

@app.route('/users/<id>', methods=['PUT'])
def modify_user(id):
    """API endpoint to update a user by ID."""
    update_data = request.json
    result = update_user(ObjectId(id), update_data)
    return jsonify({'modified_count': result.modified_count})

@app.route('/users/<id>', methods=['DELETE'])
def remove_user(id):
    """API endpoint to delete a user by ID."""
    result = delete_user(ObjectId(id))
    return jsonify({'deleted_count': result.deleted_count})

@app.route('/users/<id>', methods=['GET'])
def get_user_by_id(id):
    """API endpoint to get a user by ID."""
    user = users_collection.find_one({'_id': ObjectId(id)})
    if user:
        user['_id'] = str(user['_id'])
        return jsonify(user)
    else:
        return jsonify({'error': 'User not found'}), 404

if __name__ == '__main__':
    # Run the Flask app on port 2345
    app.run(debug=True, port=2345)
