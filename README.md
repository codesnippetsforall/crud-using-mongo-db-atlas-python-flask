# MongoDB Atlas CRUD Application

This project demonstrates how to perform CRUD operations on a MongoDB Atlas database using Python and Flask. The application connects to a MongoDB cluster, performs operations on the `users` collection, and exposes a REST API for interaction.

## Prerequisites

- Python 3.x
- MongoDB Atlas account
- Flask
- pymongo

## MongoDB Atlas Setup

1. **Sign Up for MongoDB Atlas**
   - Visit [MongoDB Atlas](https://www.mongodb.com/cloud/atlas/register) to create a free account.

2. **Create a Cluster**
   - After signing up, create a cluster. This process will take a few minutes and will set up a sample database, collection, and documents.

3. **Update Database Password**
   - Within the MongoDB Atlas console, update the password for your database.

4. **Obtain MongoDB URI**
   - Get the MongoDB URI which includes the username, password, and host details needed to connect to your database.

5. **Connect via MongoDB Compass**
   - You can also connect to your MongoDB Atlas database using MongoDB Compass from your local machine.

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd mongodbatlas
   ```

2. **Install dependencies**
   ```bash
   pip install flask pymongo
   ```

3. **Run the application**
   ```bash
   python crud_app.py
   ```

4. **Access the API**
   - The API will be available at `http://127.0.0.1:5000/`

## Developing the Python Application

1. **Install Necessary Packages**
   - Ensure you have Flask and pymongo installed:
   ```bash
   pip install flask pymongo
   ```

2. **Develop the Application**
   - Use Flask to create endpoints for CRUD operations on the `users` collection in your MongoDB database.

3. **Set the Port Number**
   - By default, Flask runs on port 5000. For this application, set the port number to 2345.

4. **Start the Application**
   - Run the application using the following command:
   ```bash
   python crud_app.py
   ```
   - The application will be accessible at `http://127.0.0.1:2345/`.

## API Endpoints

### Users
- **POST /users**: Add a new user
- **GET /users**: Retrieve all users
- **PUT /users/<id>**: Update a user by ID
- **DELETE /users/<id>**: Delete a user by ID

## Export Data

Run the script to export data from MongoDB to a JSON file:
```bash
python crud_app.py
```
This will create `users.json` in the project directory.

## Testing with Postman

1. Import the API endpoints into Postman.
2. Test each endpoint by sending requests and observing the responses.

## Performing CRUD Operations

1. **Using Postman**
   - Import the `User CRUD API.postman_collection.json` file into Postman to access predefined requests for CRUD operations.
   - Perform operations such as creating, retrieving, updating, and deleting users using the endpoints provided in the collection.

2. **Visual Aids**
   - Refer to the images in the `assets` folder for guidance on connecting to the database and using Postman:
     - `connect_db_using_mongo_db_compass_to_view_collection_documents.jpg`: Shows how to connect to the database using MongoDB Compass.
     - `connect_records_via_postman_collection_endpoints.jpg`: Demonstrates how to use Postman to connect records via collection endpoints.
     - `free_mongo_db_cluster.jpg`: Illustrates the setup of a free MongoDB cluster.

## License

This project is licensed under the MIT License.
