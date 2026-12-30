# Day 8 – Flask HTTP Methods & MongoDB CRUD

**Date:** 30 December 2026  
**Language:** Python  
**Framework:** Flask  
**Database:** MongoDB Atlas  
**Library:** PyMongo

## Overview

Day 8 focuses on learning how to build REST APIs using Flask and perform database operations using MongoDB with Python.

This practice session covers HTTP methods, JSON data handling, MongoDB fundamentals, Atlas connectivity and CRUD operations.

## Topics Covered

### 1. HTTP Methods & JSON – Flask

Learned the four main HTTP methods:

- **GET** – Retrieve data.
- **POST** – Add new data.
- **PUT** – Update existing data.
- **DELETE** – Remove data.

Other concepts:
- Returning JSON responses using `jsonify()`.
- Receiving JSON data using `request.get_json()`.
- Reading URL query parameters using `request.args`.
- Creating Flask API endpoints.
- Handling HTTP status codes such as 200, 201 and 404.

### 2. MongoDB Basics

- Introduction to databases and MongoDB.
- SQL vs NoSQL databases.
- MongoDB structure:
  - Database
  - Collection
  - Document
  - Fields and Values
- JSON and BSON basics.

### 3. MongoDB Atlas & PyMongo

- Created a MongoDB Atlas free cluster.
- Installed the PyMongo library.
- Configured database user and network access.
- Connected Python to MongoDB Atlas.
- Verified the database connection using `ping`.

### 4. MongoDB CRUD Operations

| Operation | PyMongo Method | Purpose |
|---|---|---|
| Create | `insert_one()` | Insert one document |
| Create | `insert_many()` | Insert multiple documents |
| Read | `find_one()` | Retrieve one document |
| Read | `find()` | Retrieve multiple documents |
| Update | `update_one()` | Update one document |
| Update | `update_many()` | Update multiple matching documents |
| Delete | `delete_one()` | Delete one document |
| Delete | `delete_many()` | Delete multiple matching documents |

Also explored `bulk_write()` with `UpdateOne` to perform different updates in one operation.

## Technologies Used

- Python
- Flask
- MongoDB Atlas
- PyMongo
- Postman
- MongoDB Compass

## Repository Structure

```text
DAY 8 (30-12-2026)/
│
├── Flask HTTP Methods & JSON
│   ├── getAPI.py
│   ├── addstudent.py
│   ├── addmanystudent.py
│   ├── updatestudent.py
│   └── deletestudent.py
│
├── MongoDB Basics & Connection
│   ├── testconnection.py
│   ├── pylist.py
│   ├── students.py
│   └── create.py
│
├── MongoDB CRUD
│   ├── inserting.py
│   ├── insertmany.py
│   ├── find.py
│   ├── update.py
│   ├── updatemany.py
│   ├── deleteone.py
│   └── deletemany.py
│
└── Other Practice Files
    ├── countstudent.py
    ├── findstudent.py
    ├── searchbyname.py
    ├── updatestudent.py
    ├── deletestudent.py
    └── sample.py
```

## Learning Outcome

By completing Day 8, I gained practical experience in:

- Building REST API endpoints using Flask.
- Handling JSON requests and responses.
- Understanding HTTP methods.
- Connecting Python applications to MongoDB Atlas.
- Inserting, retrieving, updating and deleting MongoDB documents.
- Working with collections and documents using PyMongo.

---

**Day 8 – Completed**

*Learning Python step by step, building practical skills through coding.*
