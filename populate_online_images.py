"""
Script to populate products with online image URLs.
Uses high-quality product images from Unsplash and other free image sources.
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce_project.settings')
django.setup()

from store.models import Product

# Product image mappings with high-quality online URLs
PRODUCT_IMAGES = {
    'Premium Wireless Headphones': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400&q=80',
    'Smart Watch': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&q=80',
    'USB-C Fast Charger': 'https://images.unsplash.com/photo-1625948515291-69613efd103f?w=400&q=80',
    'Portable SSD 1TB': 'https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=400&q=80',
    'Mechanical Keyboard': 'https://images.unsplash.com/photo-1587829191301-dc798b83add3?w=400&q=80',
    'Wireless Mouse': 'https://images.unsplash.com/photo-1586765677a235ce9c0be30f9c73e91e9ffeb59e?w=400&q=80',
    'Laptop Stand': 'https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=400&q=80',
    '4K Webcam': 'https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=400&q=80',
    'Monitor Light Bar': 'https://images.unsplash.com/photo-1565636192335-14a8f10df364?w=400&q=80',
    'USB Hub': 'https://images.unsplash.com/photo-1606934212467-275437893212?w=400&q=80',
    'Phone Stand': 'https://images.unsplash.com/photo-1545453566-a1d7e63e0f63?w=400&q=80',
    'Bluetooth Speaker': 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400&q=80',
}

def populate_images():
    """Populate all products with online image URLs"""
    total = 0
    updated = 0
    
    for product in Product.objects.all():
        total += 1
        if product.name in PRODUCT_IMAGES:
            product.image_url = PRODUCT_IMAGES[product.name]
            product.save()
            updated += 1
            print(f"✅ Updated: {product.name}")
            print(f"   URL: {product.image_url}")
        else:
            print(f"⚠️  Skipped: {product.name} (no URL mapping)")
    
    print(f"\n📊 Summary:")
    print(f"   Total Products: {total}")
    print(f"   Updated: {updated}")
    print(f"   Success Rate: {(updated/total)*100:.1f}%")

if __name__ == '__main__':
    print("🖼️  Populating products with online image URLs...\n")
    populate_images()
    print("\n✨ Done!")
