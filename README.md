# 🛍️ ShopSmart - Dynamic E-Commerce Dashboard

A fully functional Django e-commerce application with a modern dashboard, featuring product browsing, shopping cart functionality, user profiles, and advanced template features.

## 📋 Features Implemented

### ✅ Core Features
- **Base Template & Template Inheritance**: All pages extend `base.html` with consistent styling
- **Reusable Header Component**: Navigation, site name "ShopSmart", and dynamic search bar
- **Reusable Footer Component**: Displays current year dynamically and total product count
- **Home Page**: Welcome message with conditional greeting based on authentication status
- **Products Page**: Grid layout with pagination (6 items per page) and search functionality
- **Cart Page**: Add/remove items, quantity management, and dynamic total price calculation
- **Profile Page**: Display user details and shopping statistics
- **Edit Profile Page**: Update personal and address information

### ✅ Advanced Features
- **Custom Template Filter**: `format_price` - formats prices with comma separators (e.g., $1,200.50)
- **Custom Template Tag**: `total_products` - displays total product count in footer
- **Reusable Product Card**: Included template for product display in grid
- **Pagination**: Django built-in pagination with navigation controls
- **Search Functionality**: Filter products by name or description dynamically
- **Stock Management**: Shows "Out of Stock" for unavailable items
- **Authentication**: Login/logout integration with user-specific cart and profile
- **Admin Dashboard**: Full product and cart management interface

### 📁 Project Structure
```
M.Awais 310 Task 2/
├── ecommerce_project/           # Main project configuration
│   ├── settings.py              # Django settings with custom pagination
│   ├── urls.py                  # Project URL routing
│   └── wsgi.py                  # WSGI application
├── store/                        # Main Django app
│   ├── models.py                # Product, Cart, CartItem, UserProfile models
│   ├── views.py                 # All view functions (home, products, cart, profile)
│   ├── urls.py                  # App URL routing
│   ├── admin.py                 # Django admin configuration
│   └── templatetags/
│       ├── __init__.py
│       └── store_tags.py        # Custom filters and template tags
├── templates/                   # Template files
│   ├── base.html                # Base template with header/footer includes
│   ├── home.html                # Home page with conditional greeting
│   ├── products.html            # Products grid with pagination and search
│   ├── cart.html                # Shopping cart with dynamic calculations
│   ├── profile.html             # User profile display
│   ├── edit_profile.html        # Profile editing form
│   └── includes/
│       ├── header.html          # Reusable header component
│       ├── footer.html          # Reusable footer component
│       └── product_card.html    # Reusable product card
├── static/                      # Static files (CSS, JS, images)
├── manage.py                    # Django management script
├── db.sqlite3                   # SQLite database
├── populate_db.py               # Script to populate sample data
└── README.md                    # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation

1. **Navigate to the project directory**:
   ```bash
   cd "M.Awais 310 Task 2"
   ```

2. **Install required packages** (if not already installed):
   ```bash
   pip install django
   ```

3. **Run migrations** (already done):
   ```bash
   python manage.py migrate
   ```

4. **Create a superuser** (already created - username: `admin`, password: `admin123`):
   ```bash
   python manage.py createsuperuser
   ```

5. **Populate sample data** (already done):
   ```bash
   python populate_db.py
   ```

6. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

7. **Access the application**:
   - Home Page: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/
   - Products: http://127.0.0.1:8000/products/
   - Cart: http://127.0.0.1:8000/cart/
   - Profile: http://127.0.0.1:8000/profile/

## 👤 Default Login Credentials
- **Username**: `admin`
- **Password**: `admin123`

## 📊 Sample Data
The database comes pre-populated with 12 sample products:
1. Premium Wireless Headphones - $199.99 (25 in stock)
2. Smart Watch - $299.99 (15 in stock)
3. USB-C Fast Charger - $49.99 (50 in stock)
4. Portable SSD 1TB - $129.99 (30 in stock)
5. Mechanical Keyboard - $149.99 (20 in stock)
6. Wireless Mouse - $79.99 (40 in stock)
7. Laptop Stand - $59.99 (35 in stock)
8. 4K Webcam - $179.99 (12 in stock)
9. Monitor Light Bar - $99.99 (18 in stock)
10. USB Hub - $39.99 (0 in stock - OUT OF STOCK)
11. Phone Stand - $19.99 (60 in stock)
12. Bluetooth Speaker - $89.99 (28 in stock)

## 🎨 Template Features

### Base Template (base.html)
- Responsive design with CSS Grid and Flexbox
- Integrated header and footer using `{% include %}`
- Clean, modern styling
- Mobile-friendly layout

### Header Component (includes/header.html)
- ShopSmart logo with emoji
- Navigation links: Home, Products, Cart, Profile
- Dynamic search bar for product filtering
- Cart badge showing item count (when logged in)
- Login/Logout links based on authentication

### Footer Component (includes/footer.html)
- About ShopSmart section
- Displays current year dynamically using `{% now %}`
- Shows total product count using custom template tag `{% total_products %}`
- Copyright information

### Product Card (includes/product_card.html)
- Reusable template for displaying products
- Shows product image (or placeholder emoji)
- Product name, description (truncated)
- Price formatted using `format_price` filter
- Stock status: "In Stock" or "Out of Stock" using if tag
- "Add to Cart" button (for authenticated users)

### Home Page (home.html)
- **If-else logic**: Different welcome message based on authentication
  - If authenticated: "Welcome back, {username}!"
  - If not authenticated: "Sign in to start shopping."
- Feature boxes highlighting store benefits
- Call-to-action buttons

### Products Page (products.html)
- **For loop**: Iterates through products and includes product cards
- Detailed comments explaining the loop structure
- Dynamic search functionality
- Pagination with navigation controls (First, Previous, Next, Last)
- Displays product grid or "No Products Found" message

### Cart Page (cart.html)
- Shows all items in user's cart
- **Dynamic price calculation**: Subtotal, Shipping, Tax, Total
- Quantity management (update/remove items)
- Order summary sidebar
- Empty cart message if no items

### Profile Pages (profile.html & edit_profile.html)
- Display user personal and address information
- Edit profile form with validation
- Account statistics
- Quick action links

## 🏷️ Custom Template Tags & Filters

### Custom Filter: `format_price`
Formats decimal values as currency with thousand separators and 2 decimal places.
```django
{{ product.price|format_price }}
<!-- Output: $1,200.50 -->
```

### Custom Template Tag: `total_products`
Returns the total count of products in the store.
```django
{% total_products as product_count %}
<p>Total Products: {{ product_count }}</p>
```

### Custom Filter: `multiply`
Multiplies two numbers (useful for tax calculations).
```django
{{ total_price|multiply:0.1 }}
```

## 🗄️ Database Models

### Product Model
- name: CharField
- description: TextField
- price: DecimalField
- stock: IntegerField
- image: ImageField (optional)
- created_at: DateTimeField
- updated_at: DateTimeField
- Property: `in_stock` - returns True if stock > 0

### Cart Model
- user: OneToOneField (User)
- created_at: DateTimeField
- updated_at: DateTimeField
- Property: `total_price` - sum of all cart items
- Property: `item_count` - total quantity of items

### CartItem Model
- cart: ForeignKey (Cart)
- product: ForeignKey (Product)
- quantity: PositiveIntegerField
- added_at: DateTimeField
- Method: `get_total_price()` - returns item total

### UserProfile Model
- user: OneToOneField (User)
- phone: CharField
- address: TextField
- city: CharField
- country: CharField
- postal_code: CharField
- created_at, updated_at: DateTimeField

## 📝 View Functions

| URL | View | Method |
|-----|------|--------|
| `/` | `home` | GET |
| `/products/` | `products` | GET (with search & pagination) |
| `/cart/` | `cart` | GET (requires login) |
| `/cart/add/<id>/` | `add_to_cart` | GET (requires login) |
| `/cart/remove/<id>/` | `remove_from_cart` | GET (requires login) |
| `/cart/update/<id>/` | `update_cart_item` | POST (requires login) |
| `/profile/` | `profile` | GET (requires login) |
| `/profile/edit/` | `edit_profile` | GET/POST (requires login) |

## 🔒 Authentication
- Login required for: Cart, Add to Cart, Profile
- Automatic redirect to login page for unauthorized access
- Cart and Profile automatically created for new authenticated users

## 🎯 Key Django Concepts Demonstrated

1. **Template Inheritance**: All pages extend base.html
2. **Template Includes**: Reusable header, footer, and product card
3. **Template Tags & Filters**: Custom filters and template tags
4. **If-Else Statements**: Conditional content based on user authentication
5. **For Loops**: Iterating through product collections
6. **Template Comments**: Explaining loop and functionality
7. **Pagination**: Django Paginator for product listing
8. **Form Handling**: Profile editing with CSRF protection
9. **Static Files**: CSS styling in base template
10. **Admin Interface**: Complete CRUD operations for all models

## 🖥️ Admin Access
1. Go to http://127.0.0.1:8000/admin/
2. Login with:
   - Username: `admin`
   - Password: `admin123`
3. Manage products, carts, users, and profiles

## 📱 Responsive Design
- Mobile-friendly layout with CSS media queries
- Responsive grid for products
- Mobile-optimized forms and navigation

## 🔧 Customization

### Adding More Products
Edit `populate_db.py` and add to the `products_data` list, then run:
```bash
python populate_db.py
```

### Modifying Pagination
Edit `ITEMS_PER_PAGE` in `ecommerce_project/settings.py`

### Changing Styling
Edit CSS in `templates/base.html` within the `<style>` tag

## ⚠️ Notes
- This is a development server. Do not use in production.
- For production, use a production WSGI server (Gunicorn, uWSGI)
- Set `DEBUG = False` in production
- Use a proper database (PostgreSQL, MySQL) instead of SQLite
- Configure environment variables for security

## 📚 Django Documentation
- [Django Official Documentation](https://docs.djangoproject.com/)
- [Django Templates](https://docs.djangoproject.com/en/5.2/topics/templates/)
- [Django Forms](https://docs.djangoproject.com/en/5.2/topics/forms/)
- [Django Admin](https://docs.djangoproject.com/en/5.2/ref/contrib/admin/)

## 🎓 Learning Outcomes
This project demonstrates:
- Django project structure and configuration
- Model-View-Template (MVT) architecture
- Template inheritance and includes
- Custom template tags and filters
- Authentication and authorization
- Form handling and validation
- Database modeling and relationships
- Admin interface customization
- Pagination and search functionality
- Responsive web design

---

**Created**: November 16, 2025
**Django Version**: 5.2.7
**Python Version**: 3.8+
