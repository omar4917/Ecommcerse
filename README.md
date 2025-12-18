# E-commerce Project

A full-featured E-commerce website built with Django.

## Setup Instructions

1. **Install Dependencies:**
   ```bash
   pip install django pillow
   ```

2. **Initialize Database:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Load Test Data:**
   Run the following command to create an admin user and sample products:
   ```bash
   python manage.py setup_test_data
   ```
   *Admin Credentials:*
   - Username: `admin`
   - Password: `admin1234`
   - Email: `admin@example.com`

4. **Run Server:**
   ```bash
   python manage.py runserver 8888
   ```

5. **Access the Site:**
   - Store: [http://127.0.0.1:8888](http://127.0.0.1:8888)
   - Admin: [http://127.0.0.1:8888/admin](http://127.0.0.1:8888/admin)

## Features
- User Authentication (Login/Register/Dashboard)
- Product Management (Categories, Variations, Stock)
- Shopping Cart (AJAX-like updates, Session/DB persistence)
- Checkout Flow (Billing Address, Order Summary)
- Payments (Cash on Delivery simulation)
- Order Management (Admin panel)

## Project Structure
- `core`: Base logic and Home page.
- `accounts`: User and Profile management.
- `products`: Models for Catalog.
- `cart`: Shopping cart logic.
- `orders`: Order processing.

## Notes
- Images are stored in `media/`.
- Static files (CSS/JS) are in `static/`.
- Templates uses Bootstrap 5.
