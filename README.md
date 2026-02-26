API-First Role-Based Digital Marketplace
Project Overview

This is a role-based digital marketplace built using Flask following an API-first architecture. The system allows sellers to upload digital products and buyers to browse and purchase them. Authentication is implemented using JWT, and the database is managed using SQLAlchemy ORM with SQLite.

Tech Stack

Backend:

Python

Flask

Flask-JWT-Extended

SQLAlchemy

SQLite

Frontend:

HTML

Bootstrap

JavaScript (Fetch API)

Features

Authentication:

User registration

User login with JWT

Protected routes

Seller:

Add product

View seller products

Delete product

Buyer:

View marketplace

Purchase product

View purchase history

Database Design

Tables:

User
Product
Purchase

Relationships:

One seller to many products

Many buyers to many products via purchase table

API Endpoints

POST /register
POST /login
GET /profile
POST /products
GET /products
GET /seller/products
DELETE /products/<id>
POST /buy/<id>
GET /my-purchases

How To Run Locally

Clone the repository:

git clone <your-repo-url>

Navigate into project folder:

cd api-marketplace

Create virtual environment:

python -m venv venv

Activate environment:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Run server:

python run.py

Future Improvements

Password hashing

Payment integration

Deployment

PostgreSQL migration
