import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from django.contrib.auth.models import User
from store.models import Product, Cart, UserProfile

# Create a test user
user, created = User.objects.get_or_create(username='admin')
if not user.has_usable_password():
    user.set_password('admin123')
    user.save()

# Create Cart for admin user
Cart.objects.get_or_create(user=user)

# Create UserProfile for admin user
UserProfile.objects.get_or_create(user=user)

# Add sample products
products_data = [
    {
        'name': 'Premium Wireless Headphones',
        'description': 'High-quality wireless headphones with noise cancellation and 30-hour battery life',
        'price': 199.99,
        'stock': 25
    },
    {
        'name': 'Smart Watch',
        'description': 'Feature-rich smartwatch with heart rate monitor and fitness tracking',
        'price': 299.99,
        'stock': 15
    },
    {
        'name': 'USB-C Fast Charger',
        'description': '65W USB-C fast charger compatible with most devices',
        'price': 49.99,
        'stock': 50
    },
    {
        'name': 'Portable SSD 1TB',
        'description': 'Ultra-fast portable solid state drive with 1TB storage capacity',
        'price': 129.99,
        'stock': 30
    },
    {
        'name': 'Mechanical Keyboard',
        'description': 'RGB mechanical keyboard with customizable switches',
        'price': 149.99,
        'stock': 20
    },
    {
        'name': 'Wireless Mouse',
        'description': 'Ergonomic wireless mouse with precision tracking',
        'price': 79.99,
        'stock': 40
    },
    {
        'name': 'Laptop Stand',
        'description': 'Adjustable aluminum laptop stand for ergonomic setup',
        'price': 59.99,
        'stock': 35
    },
    {
        'name': '4K Webcam',
        'description': 'Crystal clear 4K webcam with auto-focus and built-in microphone',
        'price': 179.99,
        'stock': 12
    },
    {
        'name': 'Monitor Light Bar',
        'description': 'Screenbar monitor light for eye comfort and reduced eye strain',
        'price': 99.99,
        'stock': 18
    },
    {
        'name': 'USB Hub',
        'description': '7-port USB hub with fast charging support',
        'price': 39.99,
        'stock': 0  # Out of stock
    },
    {
        'name': 'Phone Stand',
        'description': 'Adjustable phone stand for desk or table',
        'price': 19.99,
        'stock': 60
    },
    {
        'name': 'Bluetooth Speaker',
        'description': 'Portable Bluetooth speaker with 360-degree sound',
        'price': 89.99,
        'stock': 28
    },
]

for product_data in products_data:
    Product.objects.get_or_create(
        name=product_data['name'],
        defaults={
            'description': product_data['description'],
            'price': product_data['price'],
            'stock': product_data['stock']
        }
    )

print("Sample data created successfully!")
print(f"Total products: {Product.objects.count()}")
