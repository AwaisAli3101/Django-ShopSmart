"""
Script to update product images in the database
Assigns generated images to products by their ID
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from store.models import Product
from django.core.files.base import ContentFile

print("📸 Updating product images in database...")

# Get all products
products = Product.objects.all()

for product in products:
    # Create image filename based on product ID
    image_filename = f'products/product_{product.id}.png'
    image_path = os.path.join('media', image_filename)
    
    # Check if image file exists
    if os.path.exists(image_path):
        # Open and read the image file
        with open(image_path, 'rb') as f:
            image_data = f.read()
        
        # Save to product's image field
        product.image.save(f'product_{product.id}.png', ContentFile(image_data), save=True)
        print(f"✅ Updated: {product.name} (ID: {product.id})")
    else:
        print(f"⚠️  Image not found for {product.name}: {image_path}")

print(f"\n🎉 All products updated with images!")
print(f"📊 Total products updated: {Product.objects.filter(image__isnull=False).exclude(image='').count()}")
