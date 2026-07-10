API Endpoints Summary
Authentication
POST /api/token/ - Login and get JWT token

POST /api/token/refresh/ - Refresh JWT token

Users
GET /api/users/ - List users

POST /api/users/ - Create user

GET /api/users/{id}/ - Get user details

PUT /api/users/{id}/ - Update user

DELETE /api/users/{id}/ - Delete user

POST /api/users/{id}/change_password/ - Change user password

Categories
GET /api/categories/ - List categories

POST /api/categories/ - Create category (admin only)

GET /api/categories/{id}/ - Get category details

PUT /api/categories/{id}/ - Update category (admin only)

DELETE /api/categories/{id}/ - Delete category (admin only)

Products
GET /api/products/ - List products (with search/filter)

POST /api/products/ - Create product (admin only)

GET /api/products/{id}/ - Get product details

PUT /api/products/{id}/ - Update product (admin only)

PATCH /api/products/{id}/ - Partial update

DELETE /api/products/{id}/ - Delete product (admin only)

POST /api/products/{id}/update_quantity/ - Update quantity

POST /api/products/{id}/upload_media/ - Upload media

DELETE /api/products/{id}/delete_media/ - Delete media

Audit Logs
GET /api/audit-logs/ - List audit logs

GET /api/audit-logs/{id}/ - Get audit log details

GET /api/audit-logs/recent/ - Get recent audit logs

Features Implemented
✅ Core CRUD Operations - Products, categories, users
✅ Pagination & Search - List with pagination and filters
✅ Media Handling - Upload photos/videos for products
✅ JWT Authentication - Secure token-based auth
✅ Role-Based Access - Admin and Staff permissions
✅ Audit Logging - Track all quantity changes
✅ Swagger/OpenAPI - Auto-generated API documentation
✅ File Upload - Local storage for media files
✅ Search/Filter - Search by name, category, quantity ranges
✅ SQLite Database - Simple setup, easy to switch to PostgreSQL

This complete Django REST API provides all the functionality required for your warehouse inventory system with a clean, documented codebase and easy deployment options.