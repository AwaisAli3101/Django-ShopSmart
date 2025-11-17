# 📖 Template Features & Implementation Guide

## Overview
This document details all the template features implemented in the ShopSmart e-commerce dashboard, fulfilling all requirements from the specification.

---

## 1. Base Template & Includes ✅

### `base.html` - Foundation Template
**Location**: `templates/base.html`

**Features**:
- Contains main HTML structure with responsive design
- Loads CSS styles inline with media queries for responsiveness
- Includes reusable header and footer components
- Defines base CSS variables and styling
- Mobile-friendly viewport meta tags
- All child templates extend this template

**Template Blocks**:
```django
{% block title %}...{% endblock %}      <!-- Page title -->
{% block extra_css %}...{% endblock %}   <!-- Page-specific CSS -->
{% block content %}...{% endblock %}     <!-- Main content area -->
```

**Key Include Statements**:
```django
{% include 'includes/header.html' %}    <!-- Reusable header -->
{% include 'includes/footer.html' %}    <!-- Reusable footer -->
```

---

## 2. Header Component ✅

### `includes/header.html` - Reusable Header

**Features**:
- **Site Name**: Displays "🛍️ ShopSmart" as main logo
- **Navigation Links**: Home, Products, Cart, Profile (conditional based on login)
- **Search Bar**: Dynamic product search with form submission
- **Cart Badge**: Shows item count when user is logged in
- **Login/Logout**: Conditional display based on authentication status

**HTML Structure**:
```html
<header>
  <div class="header-container">
    <!-- Logo/Site Name -->
    <a href="{% url 'home' %}" class="logo">🛍️ ShopSmart</a>
    
    <!-- Search Bar (included in all pages) -->
    <div class="search-bar">
      <form method="get" action="{% url 'products' %}">
        <input type="text" name="q" placeholder="Search products...">
        <button type="submit">Search</button>
      </form>
    </div>
    
    <!-- Navigation -->
    <nav>
      <a href="{% url 'home' %}">Home</a>
      <a href="{% url 'products' %}">Products</a>
      <a href="{% url 'cart' %}">🛒 Cart
        {% if user.is_authenticated and user.cart.item_count > 0 %}
          <span class="cart-badge">{{ user.cart.item_count }}</span>
        {% endif %}
      </a>
      <!-- Conditional Profile/Login Links -->
    </nav>
  </div>
</header>
```

**Key Features**:
- Sticky positioning for quick access
- Responsive flex layout
- Active link highlighting based on current page
- Dynamic cart badge using template variables

---

## 3. Footer Component ✅

### `includes/footer.html` - Reusable Footer

**Features**:
- **Current Year**: Displayed dynamically using `{% now "Y" %}`
- **Total Products Count**: Uses custom template tag `{% total_products %}`
- **Store Information**: About section and quick stats
- **Copyright Notice**: Auto-updates with current year

**Implementation**:
```django
<!-- Current Year (Dynamic) -->
<p>&copy; {% now "Y" %} ShopSmart. All rights reserved.</p>

<!-- Total Products Count (Custom Template Tag) -->
<p>Total Products: {% total_products as product_count %}{{ product_count }}</p>
```

---

## 4. Home Page ✅

### `home.html` - Welcome Page with Conditional Logic

**File**: `templates/home.html`

**If-Else Implementation**:
```django
{% if user.is_authenticated %}
    <h1>Welcome back, {{ user.username }}! 👋</h1>
    <p>Continue shopping and find amazing products on ShopSmart</p>
{% else %}
    <h1>Welcome to ShopSmart 🛍️</h1>
    <p>Sign in to start shopping and discover amazing products</p>
{% endif %}
```

**Features**:
- Personalized greeting for authenticated users
- Generic welcome for anonymous visitors
- Feature boxes highlighting store benefits
- Call-to-action buttons
- Responsive hero section

---

## 5. Products Page ✅

### `products.html` - Grid Layout with For Loop

**File**: `templates/products.html`

**For Loop Implementation** (with detailed comments):
```django
{% for product in products %}
    <!-- 
    For loop iterating through all products from the current page
    Each product is passed to the reusable product_card include template
    This allows for a clean, maintainable product display structure
    -->
    {% include 'includes/product_card.html' %}
{% endfor %}
```

**Features**:
- Grid layout (3-4 columns on desktop, responsive)
- 6 items per page with pagination
- For loop iterates through paginated products
- Each product displayed via reusable include
- Search functionality filters products
- Stock status checking with if statement

**Stock Status Logic** (inside product_card):
```django
<!-- Check stock status: If stock is 0, show "Out of Stock" using an if tag -->
{% if product.stock == 0 %}
    <span class="stock-status out-of-stock">Out of Stock</span>
{% else %}
    <span class="stock-status in-stock">In Stock ({{ product.stock }})</span>
{% endif %}
```

---

## 6. Product Card Include ✅

### `includes/product_card.html` - Reusable Component

**File**: `templates/includes/product_card.html`

**Included In**: products.html (via for loop)

**Features**:
- Product image or placeholder emoji
- Product name and description (truncated to 15 words)
- Price formatted with custom filter: `{{ product.price|format_price }}`
- Stock status with if-else logic
- "Add to Cart" button for authenticated users
- Responsive card layout

**Key Template Elements**:
```django
<!-- Load custom template tags and filters -->
{% load store_tags %}

<!-- Price Formatting with Custom Filter -->
<span class="price">{{ product.price|format_price }}</span>
<!-- Output: $1,200.50 -->

<!-- Stock Status Check -->
{% if product.stock == 0 %}
    <span class="stock-status out-of-stock">Out of Stock</span>
{% else %}
    <span class="stock-status in-stock">In Stock ({{ product.stock }})</span>
{% endif %}

<!-- Conditional Button for Authenticated Users -->
{% if user.is_authenticated %}
    {% if product.stock > 0 %}
        <a href="{% url 'add_to_cart' product.id %}" class="btn btn-small">Add to Cart</a>
    {% else %}
        <button class="btn btn-small" disabled>Out of Stock</button>
    {% endif %}
{% else %}
    <a href="{% url 'admin:login' %}" class="btn btn-small">Sign in to Buy</a>
{% endif %}
```

---

## 7. Cart Page ✅

### `cart.html` - Dynamic Price Calculation

**File**: `templates/cart.html`

**For Loop for Cart Items**:
```django
{% for item in cart_items %}
    <!-- Display each item in the cart with product details -->
    <div class="cart-item">
        <h3>{{ item.product.name }}</h3>
        <p><strong>Unit Price:</strong> {{ item.product.price|format_price }}</p>
        <strong>{{ item.get_total_price|format_price }}</strong>
        <small>{{ item.quantity }} x {{ item.product.price|format_price }}</small>
    </div>
{% endfor %}
```

**Dynamic Price Calculation**:
```django
<!-- Subtotal -->
<div class="summary-row">
    <span>Subtotal:</span>
    <span>{{ total_price|format_price }}</span>
</div>

<!-- Shipping (Fixed) -->
<div class="summary-row">
    <span>Shipping:</span>
    <span>$10.00</span>
</div>

<!-- Tax (10% of total) -->
<div class="summary-row">
    <span>Tax (10%):</span>
    <span>${{ total_price|multiply:0.1|floatformat:2 }}</span>
</div>

<!-- Total with All Calculations -->
<div class="summary-row total">
    <span>Total:</span>
    <span>${{ total_price|add:10|add:total_price|multiply:0.1|floatformat:2 }}</span>
</div>
```

**Features**:
- Template inheritance from base.html
- For loop through cart items
- Dynamic calculations using filters
- Quantity management form
- Remove item functionality
- Empty cart message

---

## 8. Profile Page ✅

### `profile.html` - User Details Display

**File**: `templates/profile.html`

**Features**:
- Extends base.html for template inheritance
- Displays user personal information
- Shows address details
- Account statistics sidebar
- Edit profile link
- Responsive two-column layout

**Template Variables**:
```django
<!-- User Information -->
{{ user.first_name }}
{{ user.last_name }}
{{ user.username }}
{{ user.email }}
{{ user.date_joined|date:"F d, Y" }}

<!-- Profile Information -->
{{ profile.phone }}
{{ profile.address }}
{{ profile.city }}
{{ profile.country }}
{{ profile.postal_code }}
```

---

## 9. Custom Template Filter ✅

### `format_price` Filter

**Location**: `store/templatetags/store_tags.py`

**Implementation**:
```python
@register.filter
def format_price(value):
    """
    Custom filter to format prices with comma separators and 2 decimal places.
    Usage: {{ price|format_price }}
    Example: 1200.5 becomes $1,200.50
    """
    try:
        value = float(value)
        return f"${intcomma(f'{value:.2f}')}"
    except (ValueError, TypeError):
        return value
```

**Usage**:
```django
{{ product.price|format_price }}
{{ total_price|format_price }}
{{ item.get_total_price|format_price }}
```

**Output Examples**:
- Input: `199.99` → Output: `$199.99`
- Input: `1200.5` → Output: `$1,200.50`
- Input: `10000` → Output: `$10,000.00`

---

## 10. Custom Template Tag ✅

### `total_products` Template Tag

**Location**: `store/templatetags/store_tags.py`

**Implementation**:
```python
@register.simple_tag
def total_products():
    """
    Custom template tag to return the total number of products in the store.
    Usage: {% total_products as product_count %}
    """
    return Product.objects.count()
```

**Usage**:
```django
{% total_products as product_count %}
<p>Total Products: {{ product_count }}</p>
```

**Used In**: Footer (`includes/footer.html`)

**Output Example**: 
- "Total Products: 12"

---

## 11. Pagination ✅

### Django Built-in Pagination

**Implementation in View** (`views.py`):
```python
paginator = Paginator(products_list, settings.ITEMS_PER_PAGE)  # 6 items per page
page_number = request.GET.get('page', 1)
page_obj = paginator.get_page(page_number)
```

**Template Implementation** (`products.html`):
```django
{% if page_obj.has_other_pages %}
    <div class="pagination">
        {% if page_obj.has_previous %}
            <a href="?page=1{% if search_query %}&q={{ search_query }}{% endif %}">First</a>
            <a href="?page={{ page_obj.previous_page_number }}...">Previous</a>
        {% endif %}

        {% for num in page_obj.paginator.page_range %}
            {% if page_obj.number == num %}
                <span class="current">{{ num }}</span>
            {% else %}
                <a href="?page={{ num }}...">{{ num }}</a>
            {% endif %}
        {% endfor %}

        {% if page_obj.has_next %}
            <a href="?page={{ page_obj.next_page_number }}...">Next</a>
            <a href="?page={{ page_obj.paginator.num_pages }}...">Last</a>
        {% endif %}
    </div>
{% endif %}
```

**Features**:
- First/Previous/Next/Last navigation
- Current page highlighted
- Query parameters preserved when searching
- Responsive button layout

---

## 12. Search Functionality ✅

### Dynamic Product Search

**Search Bar** (in header):
```django
<form method="get" action="{% url 'products' %}">
    <input type="text" name="q" placeholder="Search products..." value="{{ search_query }}">
    <button type="submit">Search</button>
</form>
```

**View Implementation**:
```python
search_query = request.GET.get('q', '')

if search_query:
    products_list = Product.objects.filter(
        Q(name__icontains=search_query) | Q(description__icontains=search_query)
    )
else:
    products_list = Product.objects.all()
```

**Features**:
- Case-insensitive search
- Searches both name and description
- Results are paginated
- Search term preserved in input
- "Clear" button to reset search

---

## 13. Template Inheritance ✅

### Hierarchy Structure

```
base.html (Main template)
├── home.html
├── products.html
│   └── Includes: product_card.html
├── cart.html
├── profile.html
├── edit_profile.html
└── Includes:
    ├── header.html
    └── footer.html
```

**Inheritance Example** (products.html):
```django
{% extends 'base.html' %}
{% load store_tags %}

{% block title %}Products - ShopSmart{% endblock %}

{% block extra_css %}
    <!-- Page-specific CSS -->
{% endblock %}

{% block content %}
    <!-- Page content -->
{% endblock %}
```

---

## 14. Template Tags & Filters Summary

| Filter/Tag | Type | Usage | Output |
|-----------|------|-------|--------|
| `format_price` | Filter | `{{ price\|format_price }}` | `$1,200.50` |
| `total_products` | Tag | `{% total_products as count %}` | `12` |
| `multiply` | Filter | `{{ val\|multiply:0.1 }}` | Decimal result |
| `add` | Filter | `{{ val\|add:10 }}` | Sum result |
| `floatformat` | Filter | `{{ val\|floatformat:2 }}` | `X.XX` |
| `truncatewords` | Filter | `{{ text\|truncatewords:15 }}` | Shortened text |
| `now` | Tag | `{% now "Y" %}` | `2025` |
| `date` | Filter | `{{ date\|date:"F d, Y" }}` | `January 01, 2025` |
| `if` | Tag | `{% if condition %}` | Block execution |
| `for` | Tag | `{% for item in items %}` | Loop iteration |

---

## 15. Key Features by Page

### Home (`home.html`)
- ✅ Template inheritance
- ✅ If-else conditional greeting
- ✅ User variable display: `{{ user.username }}`
- ✅ Feature boxes with static content

### Products (`products.html`)
- ✅ Template inheritance
- ✅ For loop with detailed comments
- ✅ Includes product_card template
- ✅ Pagination navigation
- ✅ Search parameter preservation
- ✅ Stock status if-else check

### Product Card (`includes/product_card.html`)
- ✅ Custom filter for price formatting
- ✅ If-else for stock status
- ✅ Conditional button display
- ✅ Image or placeholder display

### Cart (`cart.html`)
- ✅ Template inheritance
- ✅ For loop through items
- ✅ Dynamic calculations using filters
- ✅ Custom filters in calculations
- ✅ Form for quantity updates

### Profile (`profile.html`)
- ✅ Template inheritance
- ✅ User and profile variable display
- ✅ Date formatting filter
- ✅ Sidebar statistics

---

## 16. Django Template Concepts Used

✅ **Template Inheritance**: Multi-level template hierarchy
✅ **Includes**: Reusable components (header, footer, product_card)
✅ **Template Tags**: `{% load %}`, `{% if %}`, `{% for %}`, `{% now %}`, custom tags
✅ **Filters**: Built-in and custom filters with `|` operator
✅ **Template Variables**: Django view context variables
✅ **URL Reversing**: `{% url 'view_name' args %}`
✅ **CSRF Protection**: `{% csrf_token %}` in forms
✅ **Conditional Logic**: if-else, nested conditions
✅ **Loop Logic**: for loops with `{% empty %}` fallback
✅ **Comments**: `{# Comment #}` and `<!-- Comments -->`

---

## 17. Static Files

**Location**: `static/` directory

**Included in base.html**:
- Responsive CSS with media queries
- Mobile-first design approach
- Grid and Flexbox layouts
- Hover effects and transitions
- Button styles and states

---

## Summary of Requirements Met

| Requirement | File | Status |
|-------------|------|--------|
| Base Template with Header | base.html, includes/header.html | ✅ |
| Base Template with Footer | base.html, includes/footer.html | ✅ |
| Header with Site Name | includes/header.html | ✅ |
| Header with Navigation | includes/header.html | ✅ |
| Footer with Current Year | includes/footer.html | ✅ |
| Footer with Product Count | includes/footer.html | ✅ |
| Home with If-Else Logic | home.html | ✅ |
| Products in Grid with For Loop | products.html | ✅ |
| Product Card Include | includes/product_card.html | ✅ |
| Stock Status Check | includes/product_card.html | ✅ |
| Cart with Dynamic Calculation | cart.html | ✅ |
| Profile Page | profile.html | ✅ |
| Template Inheritance | All pages | ✅ |
| Custom Price Filter | store_tags.py | ✅ |
| Custom Product Count Tag | store_tags.py | ✅ |
| Pagination | products.html | ✅ |
| Search Functionality | header.html, products.html | ✅ |

---

**Total Features Implemented: 17/17 ✅**
