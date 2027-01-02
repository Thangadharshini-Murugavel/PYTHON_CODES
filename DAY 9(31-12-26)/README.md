# Day 9 – Flask + MongoDB (31-12-2026)

This folder contains practical exercises on connecting Flask with MongoDB Atlas and building REST APIs using PyMongo.

## Tasks Completed

### 1. MongoDB Connection
- Created a Flask application.
- Loaded MongoDB credentials using environment variables.
- Connected to MongoDB Atlas using `MongoClient`.
- Selected the `college_db` database and required collection.
- Verified the connection using the `ping` command.

### 2. POST – Create a User
- Created a `POST /users` endpoint.
- Received JSON data using `request.get_json()`.
- Inserted data using `insert_one()`.
- Returned the generated MongoDB ID.
- Used HTTP status code `201`.

### 3. GET – Retrieve All Products
- Created a `GET /products` endpoint.
- Retrieved documents using `find()`.
- Iterated through documents using a `for` loop.
- Converted MongoDB `_id` from ObjectId to string.
- Returned product data using `jsonify()`.

### 4. GET – Retrieve Product by ID
- Created a `GET /products/<id>` endpoint.
- Converted the URL ID into MongoDB `ObjectId`.
- Retrieved a product using `find_one()`.
- Handled invalid and non-existing IDs.

### 5. PUT – Update Product
- Created a `PUT /products/<int:product_id>` endpoint.
- Received ProductID through the URL.
- Accepted updated details using JSON.
- Updated documents using `update_one()` and `$set`.
- Checked `matched_count` to verify whether the product exists.

### 6. DELETE – Delete Product
- Created a `DELETE /products/<int:product_id>` endpoint.
- Deleted documents using `delete_one()`.
- Checked `deleted_count` to verify deletion.
- Returned appropriate success and not-found responses.

### 7. Complete Products API and Final Testing
- Combined all five CRUD operations in one Flask application.
- Tested API endpoints using Postman.
- Tested missing-product scenarios.
- Verified inserted, updated and deleted documents in MongoDB Atlas.

## Theory Covered

- Flask application setup and routing
- HTTP methods: GET, POST, PUT and DELETE
- REST API fundamentals
- JSON request and response handling
- `request.get_json()` and `jsonify()`
- HTTP status codes: 200, 201, 400 and 404
- MongoDB Atlas connection using PyMongo
- Databases, collections and documents
- Environment variables and `python-dotenv`
- Password encoding using `quote_plus()`
- MongoDB ObjectId and string conversion
- PyMongo CRUD methods:
  - `insert_one()`
  - `find()`
  - `find_one()`
  - `update_one()`
  - `delete_one()`
- MongoDB query filters and `$set`
- `matched_count` and `deleted_count`
- Error handling and Postman testing

## Files

| File | Description |
|---|---|
| `app.py` | MongoDB connection and verification |
| `postcreate.py` | POST API to create a user |
| `app1.py` | GET API to retrieve all products |
| `app2.py` | GET API to retrieve a product by ObjectId |
| `updateapp.py` | PUT API to update a product |
| `delete.py` | Combined Products CRUD API |
| `final.py` | Final consolidated Products API |
| `python.py` | Supporting Python file |

## Technologies Used

- Python
- Flask
- MongoDB Atlas
- PyMongo
- Postman
- python-dotenv
- certifi

## Setup

Install the required packages:

```bash
pip install flask pymongo python-dotenv certifi
```

Create a `.env` file for the exercise files using username and password variables:

```env
MONGO_USERNAME=your_mongodb_username
MONGO_PASSWORD=your_mongodb_password
```

The consolidated `final.py` uses the `MONGO_URI` environment variable for its MongoDB connection.

**Security:** Never upload your `.env` file or expose MongoDB credentials on GitHub.

## Run the Application

```bash
python final.py
```

Local server:

```text
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/products` | Add a product |
| GET | `/products` | Retrieve all products |
| GET | `/products/<id>` | Retrieve a product by ObjectId |
| PUT | `/products/<int:product_id>` | Update a product |
| DELETE | `/products/<int:product_id>` | Delete a product |

## Testing

All five Products API operations were tested using Postman. Successful responses, not-found responses and document changes were verified in MongoDB Atlas.

---

**Day 9 Status: Completed – 31 December 2026.**
