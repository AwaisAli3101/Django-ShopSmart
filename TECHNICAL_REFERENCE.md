# 🔧 Technical Reference Guide - ShopSmart E-Commerce Dashboard

## Quick Reference for Developers

---

## 📋 Table of Contents
1. [Project Setup](#project-setup)
2. [File Locations](#file-locations)
3. [Model References](#model-references)
4. [View Functions](#view-functions)
5. [Template Variables](#template-variables)
6. [URL Routing](#url-routing)
7. [Custom Template Features](#custom-template-features)
8. [Common Tasks](#common-tasks)
9. [Debugging Tips](#debugging-tips)
10. [Code Snippets](#code-snippets)

---

## Project Setup

### Install Dependencies
```bash
pip install django pillow
```

### Run Migrations
```bash
python manage.py migrate
```

### Create Superuser
```bash
python manage.py createsuperuser
```

### Start Development Server
```bash
python manage.py runserver
```

### Access Points
- Application: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

---

## File Locations

### Core Django Files
```
ecommerce_project/
├── settings.py          ← Database config, installed apps
├── urls.py              ← Project-level URL routing
└── wsgi.py              ← WSGI application entry point
```

### App Files
```
store/
├── models.py            ← Product, Cart, CartItem, UserProfile
├── views.py             ← All view functions
├── urls.py              ← App-level URL routing
├── admin.py             ← Django admin configuration
└── templatetags/
    └── store_tags.py    ← Custom filters & tags
```

### Templates
```
templates/
├── base.html            ← Base template with header/footer
├── home.html            ← Home page
├── products.html        ← Products listing
├── cart.html            ← Shopping cart
├── profile.html         ← User profile
├── edit_profile.html    ← Profile editor
└── includes/
    ├── header.html      ← Reusable header
    ├── footer.html      ← Reusable footer
    └── product_card.html ← Reusable product card
```

### Static Files
```
static/                 ← CSS, JS, images (currently empty, ready for expansion)
```

---

## Model References

### Product Model

**Fields:**
```python
id              # Auto-generated primary key
name            # CharField(max_length=200)
description     # TextField()
price           # DecimalField(max_digits=10, decimal_places=2)
stock           # IntegerField(default=0)
image           # ImageField(upload_to='products/', optional)
created_at      # DateTimeField(auto_now_add=True)
updated_at      # DateTimeField(auto_now=True)
```

**Methods:**
```python
__str__()       # Returns product name
in_stock()      # Property - returns True if stock > 0
```

**Usage:**
```python
# Get product
product = Product.objects.get(id=1)

# Check stock
if product.in_stock:
    print(f"Buy {product.name}")

# Filter products
expensive = Product.objects.filter(price__gt=100)
in_stock = Product.objects.filter(stock__gt=0)

# Search
search_results = Product.objects.filter(
    Q(name__icontains='headphones') | 
    Q(description__icontains='headphones')
)
```

---

### Cart Model

**Fields:**
```python
id          # Auto-generated primary key
user        # OneToOneField(User)
created_at  # DateTimeField(auto_now_add=True)
updated_at  # DateTimeField(auto_now=True)
```

**Properties:**
```python
total_price  # Sum of all cart item prices
item_count   # Total quantity of items
```

**Usage:**
```python
# Get or create cart
cart, created = Cart.objects.get_or_create(user=request.user)

# Access cart items
items = cart.items.all()
total = cart.total_price
count = cart.item_count
```

---

### CartItem Model

**Fields:**
```python
id          # Auto-generated primary key
cart        # ForeignKey(Cart)
product     # ForeignKey(Product)
quantity    # PositiveIntegerField(default=1)
added_at    # DateTimeField(auto_now_add=True)
```

**Methods:**
```python
get_total_price()  # Returns quantity * product.price
```

**Usage:**
```python
# Get or create cart item
item, created = CartItem.objects.get_or_create(
    cart=cart,
    product=product,
    defaults={'quantity': 1}
)

# Update quantity
item.quantity = 2
item.save()

# Get total for item
total = item.get_total_price()

# Delete item
item.delete()
```

---

### UserProfile Model

**Fields:**
```python
id              # Auto-generated primary key
user            # OneToOneField(User)
phone           # CharField(max_length=20, optional)
address         # TextField(optional)
city            # CharField(max_length=100, optional)
country         # CharField(max_length=100, optional)
postal_code     # CharField(max_length=20, optional)
created_at      # DateTimeField(auto_now_add=True)
updated_at      # DateTimeField(auto_now=True)
```

**Usage:**
```python
# Get or create profile
profile, created = UserProfile.objects.get_or_create(user=request.user)

# Update profile
profile.phone = "1234567890"
profile.address = "123 Main St"
profile.city = "New York"
profile.save()

# Access from user
profile = request.user.profile
```

---

## View Functions

### home(request)
**Purpose:** Render home page with conditional greeting

**Template:** templates/home.html

**Context Variables:**
- `page_title`: "Home"

**Features:**
- If-else condition: Shows personalized greeting if authenticated
- Feature boxes
- Call-to-action buttons

---

### products(request)
**Purpose:** Display products with pagination and search

**URL:** `/products/`

**Parameters:**
- `q`: Search query (GET parameter)
- `page`: Page number (GET parameter)

**Template:** templates/products.html

**Context Variables:**
- `page_obj`: Paginator page object
- `products`: List of products for current page
- `search_query`: Current search query
- `page_title`: "Products"

**Features:**
- Pagination: 6 items per page
- Search: Filters by name or description
- For loop with product cards

---

### cart(request)
**Purpose:** Display user's shopping cart

**URL:** `/cart/`

**Requires:** `@login_required`

**Template:** templates/cart.html

**Context Variables:**
- `cart`: User's Cart object
- `cart_items`: Items in cart
- `total_price`: Cart total price
- `page_title`: "Shopping Cart"

**Features:**
- Dynamic price calculation
- Quantity management
- Item removal

---

### add_to_cart(request, product_id)
**Purpose:** Add product to user's cart

**URL:** `/cart/add/<product_id>/`

**Requires:** `@login_required`

**Behavior:**
- Gets or creates user's cart
- Gets or creates cart item
- If item exists, increments quantity
- Redirects to cart page

---

### remove_from_cart(request, item_id)
**Purpose:** Remove item from cart

**URL:** `/cart/remove/<item_id>/`

**Requires:** `@login_required`

**Behavior:**
- Finds cart item by ID
- Checks user owns the cart
- Deletes the item
- Redirects to cart page

---

### update_cart_item(request, item_id)
**Purpose:** Update quantity of cart item

**URL:** `/cart/update/<item_id>/`

**Method:** POST

**Requires:** `@login_required`

**POST Parameters:**
- `quantity`: New quantity (integer)

**Behavior:**
- Gets cart item
- If quantity > 0: updates quantity
- If quantity <= 0: deletes item
- Redirects to cart page

---

### profile(request)
**Purpose:** Display user's profile

**URL:** `/profile/`

**Requires:** `@login_required`

**Template:** templates/profile.html

**Context Variables:**
- `profile`: User's UserProfile object
- `page_title`: "Profile"

**Features:**
- User details display
- Profile information
- Account statistics

---

### edit_profile(request)
**Purpose:** Edit user's profile information

**URL:** `/profile/edit/`

**Requires:** `@login_required`

**Template:** templates/edit_profile.html

**Methods:**
- GET: Display profile form
- POST: Update profile and redirect

**POST Parameters:**
- `phone`: User's phone number
- `address`: User's address
- `city`: User's city
- `country`: User's country
- `postal_code`: User's postal code

---

## Template Variables

### Available in All Templates (Context Processors)
```django
{{ user }}              <!-- Current user object -->
{{ user.username }}     <!-- Username -->
{{ user.email }}        <!-- Email -->
{{ user.is_authenticated }}  <!-- Boolean -->
{{ user.first_name }}   <!-- First name -->
{{ user.last_name }}    <!-- Last name -->
{{ user.date_joined }}  <!-- Join date -->
{{ user.cart }}         <!-- Cart object (if user) -->
{{ user.profile }}      <!-- Profile object (if user) -->
{{ request.path }}      <!-- Current URL path -->
```

### Home Page (home.html)
```django
{{ user.username }}     <!-- Shows in welcome message -->
```

### Products Page (products.html)
```django
{{ page_obj }}          <!-- Paginator page object -->
{{ page_obj.number }}   <!-- Current page number -->
{{ page_obj.paginator.num_pages }}  <!-- Total pages -->
{{ page_obj.has_next }} <!-- Has next page? -->
{{ page_obj.has_previous }}  <!-- Has previous page? -->
{{ products }}          <!-- List of products on current page -->
{{ search_query }}      <!-- Current search term -->
```

### Product Card (includes/product_card.html)
```django
{{ product.name }}      <!-- Product name -->
{{ product.description }}  <!-- Product description -->
{{ product.price|format_price }}  <!-- Formatted price -->
{{ product.stock }}     <!-- Stock quantity -->
{{ product.in_stock }}  <!-- Boolean in stock status -->
{{ product.id }}        <!-- Product ID -->
```

### Cart Page (cart.html)
```django
{{ cart }}              <!-- Cart object -->
{{ cart_items }}        <!-- Items in cart -->
{{ cart.item_count }}   <!-- Total items -->
{{ cart.total_price }}  <!-- Cart total -->
{{ item.quantity }}     <!-- Item quantity -->
{{ item.get_total_price }} <!-- Item total -->
{{ total_price }}       <!-- Context total price -->
```

### Profile Page (profile.html)
```django
{{ user.username }}     <!-- Username -->
{{ user.email }}        <!-- Email -->
{{ user.first_name }}   <!-- First name -->
{{ user.last_name }}    <!-- Last name -->
{{ profile.phone }}     <!-- Phone number -->
{{ profile.address }}   <!-- Address -->
{{ profile.city }}      <!-- City -->
{{ profile.country }}   <!-- Country -->
{{ profile.postal_code }}  <!-- Postal code -->
```

---

## URL Routing

### Main URLs (ecommerce_project/urls.py)
```python
path('admin/', admin.site.urls)
path('', include('store.urls'))
```

### App URLs (store/urls.py)
```python
path('', views.home, name='home')
path('products/', views.products, name='products')
path('cart/', views.cart, name='cart')
path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart')
path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart')
path('cart/update/<int:item_id>/', views.update_cart_item, name='update_cart_item')
path('profile/', views.profile, name='profile')
path('profile/edit/', views.edit_profile, name='edit_profile')
```

### URL Reversing in Templates
```django
{% url 'home' %}                    <!-- / -->
{% url 'products' %}                <!-- /products/ -->
{% url 'cart' %}                    <!-- /cart/ -->
{% url 'add_to_cart' product.id %}  <!-- /cart/add/1/ -->
{% url 'profile' %}                 <!-- /profile/ -->
```

---

## Custom Template Features

### Custom Filter: format_price

**Definition:**
```python
# store/templatetags/store_tags.py
@register.filter
def format_price(value):
    try:
        value = float(value)
        return f"${intcomma(f'{value:.2f}')}"
    except (ValueError, TypeError):
        return value
```

**Usage:**
```django
{{ 1200.5|format_price }}       <!-- Output: $1,200.50 -->
{{ product.price|format_price }}
{{ total_price|format_price }}
```

---

### Custom Template Tag: total_products

**Definition:**
```python
# store/templatetags/store_tags.py
@register.simple_tag
def total_products():
    return Product.objects.count()
```

**Usage:**
```django
{% load store_tags %}
{% total_products as product_count %}
<p>Total Products: {{ product_count }}</p>
```

---

### Custom Filter: multiply

**Definition:**
```python
# store/templatetags/store_tags.py
@register.filter
def multiply(value, arg):
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return 0
```

**Usage:**
```django
{{ 100|multiply:0.1 }}          <!-- Output: 10.0 -->
{{ total_price|multiply:0.1 }}  <!-- 10% calculation -->
```

---

## Common Tasks

### Add a New Product via Admin
1. Go to `/admin/`
2. Click "Products"
3. Click "Add Product"
4. Fill in fields: name, description, price, stock
5. Click "Save"

### Add a Product via Django Shell
```python
python manage.py shell

from store.models import Product

Product.objects.create(
    name="New Product",
    description="Product description",
    price=99.99,
    stock=20
)
```

### Create a New User via Django Shell
```python
python manage.py shell

from django.contrib.auth.models import User
from store.models import Cart, UserProfile

# Create user
user = User.objects.create_user(
    username='newuser',
    email='user@example.com',
    password='password123'
)

# Create cart
Cart.objects.create(user=user)

# Create profile
UserProfile.objects.create(user=user)
```

### Query Products
```python
# All products
Product.objects.all()

# Filter by price
expensive = Product.objects.filter(price__gt=100)

# Filter by stock
in_stock = Product.objects.filter(stock__gt=0)

# Search
from django.db.models import Q
results = Product.objects.filter(
    Q(name__icontains='headphones') |
    Q(description__icontains='headphones')
)

# Pagination
from django.core.paginator import Paginator
paginator = Paginator(Product.objects.all(), 6)
page = paginator.get_page(1)
```

### Modify Settings
**File:** `ecommerce_project/settings.py`

**Common Modifications:**
```python
# Change items per page
ITEMS_PER_PAGE = 12

# Add/remove installed app
INSTALLED_APPS.append('new_app')

# Modify database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'dbname',
    }
}

# Set DEBUG (production)
DEBUG = False
ALLOWED_HOSTS = ['example.com']
```

---

## Debugging Tips

### Enable Django Debug Toolbar
```python
# Install: pip install django-debug-toolbar
# Add to INSTALLED_APPS: 'debug_toolbar'
# Add to MIDDLEWARE: 'debug_toolbar.middleware.DebugToolbarMiddleware'
# Add to urls.py: path('__debug__/', include(debug_toolbar.urls))
```

### Check Database Queries
```python
from django.db import connection
from django.test.utils import override_settings

@override_settings(DEBUG=True)
def view(request):
    # ... code ...
    print(connection.queries)
```

### Print Template Variables
```django
<!-- In template -->
{{ variable|add:"" }}  <!-- Force evaluation -->
{% debug %}            <!-- Print all variables -->
```

### Check Migrations
```bash
python manage.py showmigrations       # View all migrations
python manage.py migrate --plan       # Show migration plan
python manage.py migrate store 0001   # Migrate to specific
```

### Common Issues & Solutions

**Issue:** `TemplateDoesNotExist`
```
Solution: Check TEMPLATES.DIRS in settings.py
Make sure template file exists in correct directory
```

**Issue:** `ModuleNotFoundError: No module named 'store'`
```
Solution: Add 'store' to INSTALLED_APPS in settings.py
```

**Issue:** `ProgrammingError: relation "store_product" does not exist`
```
Solution: Run migrations:
python manage.py makemigrations
python manage.py migrate
```

**Issue:** Login redirects to incorrect URL
```
Solution: Check LOGIN_URL in settings.py
Add LOGIN_URL = '/admin/login/' if needed
```

---

## Code Snippets

### Add Custom Context Processor
```python
# store/context_processors.py
def site_info(request):
    from store.models import Product
    return {
        'total_products': Product.objects.count(),
        'site_name': 'ShopSmart'
    }

# Add to settings.py
'context_processors': [
    # ...
    'store.context_processors.site_info',
]
```

### Create Custom Template Tag
```python
# store/templatetags/store_tags.py
from django import template
register = template.Library()

@register.inclusion_tag('product_card.html')
def show_product(product):
    return {'product': product}

# Use in template
{% load store_tags %}
{% show_product product %}
```

### Add Middleware
```python
# store/middleware.py
class CustomMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        response = self.get_response(request)
        return response

# Add to MIDDLEWARE in settings.py
'store.middleware.CustomMiddleware',
```

### Create Signal Handler
```python
# store/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from store.models import UserProfile
from django.contrib.auth.models import User

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

# Add to apps.py
from django.apps import AppConfig

class StoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'store'
    
    def ready(self):
        import store.signals
```

---

## Performance Optimization

### Database Query Optimization
```python
# Use select_related for ForeignKey
items = CartItem.objects.select_related('product', 'cart')

# Use prefetch_related for reverse ForeignKey
carts = Cart.objects.prefetch_related('items')

# Use only() to fetch specific fields
products = Product.objects.only('name', 'price')

# Use filter early
expensive_in_stock = Product.objects.filter(
    price__gt=100,
    stock__gt=0
)
```

### Template Optimization
```django
<!-- Cache frequently used queries -->
{% with total_products=products.count %}
  Total: {{ total_products }}
{% endwith %}

<!-- Use spaceless to remove whitespace -->
{% spaceless %}
  <div>
    <p>{{ content }}</p>
  </div>
{% endspaceless %}
```

---

## Testing

### Run Tests
```bash
python manage.py test                # Run all tests
python manage.py test store          # Run store app tests
python manage.py test store.tests.ProductTest  # Specific test
```

### Create Test
```python
# store/tests.py
from django.test import TestCase
from store.models import Product

class ProductTest(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Test Product",
            price=99.99,
            stock=10
        )
    
    def test_product_creation(self):
        self.assertEqual(self.product.name, "Test Product")
        self.assertTrue(self.product.in_stock)
```

---

## Deployment Checklist

- [ ] Set `DEBUG = False`
- [ ] Set proper `ALLOWED_HOSTS`
- [ ] Use environment variables for `SECRET_KEY`
- [ ] Set up `STATIC_ROOT` and collect static files
- [ ] Use production database (PostgreSQL, MySQL)
- [ ] Set up HTTPS/SSL
- [ ] Configure allowed hosts
- [ ] Set up email backend
- [ ] Enable CSRF middleware
- [ ] Set `SECURE_SSL_REDIRECT = True`
- [ ] Set `SESSION_COOKIE_SECURE = True`
- [ ] Set `CSRF_COOKIE_SECURE = True`

---

**Last Updated:** November 16, 2025
**Version:** 1.0
**Django:** 5.2.7
