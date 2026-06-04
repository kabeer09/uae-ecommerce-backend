# UAE E-Commerce Backend API

A production-style E-Commerce Backend built with FastAPI, PostgreSQL, SQLAlchemy, JWT Authentication, Docker, and Docker Compose.

## Features

### Authentication

* User Registration
* User Login
* JWT Token Authentication
* Protected Routes

### User Management

* Get Current User
* List Users
* Delete User

### Product Management

* Create Product
* Get Product Details
* List Products
* Update Product
* Delete Product

### Order Management

* Create Order
* Delete Order
* Order History

### Upcoming Features

* Shopping Cart
* Wishlist
* Product Reviews & Ratings
* Address Management
* Order Tracking
* Product Categories
* Brands
* Coupons
* Inventory Management
* Admin Dashboard
* UAE Payment Gateway Integration

## Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* JWT Authentication
* Docker
* Docker Compose
* Uvicorn

## Project Structure

```text
app/
├── api/
├── core/
├── db/
├── dependencies/
├── models/
├── schemas/
└── main.py

Dockerfile
docker-compose.yml
requirements.txt
README.md
```

## Environment Variables

Create a `.env` file:


## Run with Docker

Build and start:

```bash
docker-compose up --build
```

Stop containers:

```bash
docker-compose down
```

## API Documentation

Swagger UI:

```text
http://localhost:8000/docs
```

OpenAPI:

```text
http://localhost:8000/openapi.json
```

## Example Workflow

### Register

POST `/auth/register`

```json
{
  "username": "Kabeer Ahmed",
  "email": "kabeer@gmail.com",
  "password": "123456"
}
```

### Login

POST `/auth/login`

```json
{
  "email": "kabeer@gmail.com",
  "password": "123456"
}
```

Returns JWT access token.

### Create Product

POST `/products/`

```json
{
  "name": "Copper Bottle",
  "description": "Pure Copper Water Bottle",
  "price": 999,
  "stock": 10
}
```

### Create Order

POST `/orders/`

```json
{
  "product_id": 1,
  "quantity": 1
}
```

## Database

PostgreSQL is used as the primary database.

Default database:

```text
ecommerce_db
```

## Future Roadmap

* Multi-Vendor Marketplace
* Noon-style Product Catalog
* Real-Time Order Tracking
* Warehouse Management
* AI Product Recommendations
* UAE Seller Portal
* Payment Integration
* Analytics Dashboard

## Author

Kabeer Ahmed

AI/ML Engineer | Backend Developer | FastAPI & PostgreSQL Developer
