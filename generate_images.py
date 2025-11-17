"""
Script to generate sample product images using PIL (Pillow)
Creates colorful placeholder images for products
"""
import os
from PIL import Image, ImageDraw, ImageFont
import sys

# Create media/products directory
media_dir = os.path.join(os.path.dirname(__file__), 'media', 'products')
os.makedirs(media_dir, exist_ok=True)

# Product data with colors and emojis
products = [
    {'id': 1, 'name': 'Headphones', 'color': '#FF6B6B', 'emoji': '🎧'},
    {'id': 2, 'name': 'Smart Watch', 'color': '#4ECDC4', 'emoji': '⌚'},
    {'id': 3, 'name': 'USB-C Charger', 'color': '#FFE66D', 'emoji': '🔌'},
    {'id': 4, 'name': 'SSD 1TB', 'color': '#95E1D3', 'emoji': '💾'},
    {'id': 5, 'name': 'Keyboard', 'color': '#A8E6CF', 'emoji': '⌨️'},
    {'id': 6, 'name': 'Mouse', 'color': '#FFD3B6', 'emoji': '🖱️'},
    {'id': 7, 'name': 'Laptop Stand', 'color': '#FFAAA5', 'emoji': '📱'},
    {'id': 8, 'name': '4K Webcam', 'color': '#FF8B94', 'emoji': '📷'},
    {'id': 9, 'name': 'Monitor Light', 'color': '#B4A7D6', 'emoji': '💡'},
    {'id': 10, 'name': 'USB Hub', 'color': '#FFB0E0', 'emoji': '🔗'},
    {'id': 11, 'name': 'Phone Stand', 'color': '#C1FFD7', 'emoji': '📱'},
    {'id': 12, 'name': 'Speaker', 'color': '#CAFFBF', 'emoji': '🔊'},
]

print("📸 Generating product images...")

for product in products:
    # Create image with gradient background
    img = Image.new('RGB', (400, 400), color='white')
    draw = ImageDraw.Draw(img)
    
    # Convert hex color to RGB
    color = product['color']
    r = int(color[1:3], 16)
    g = int(color[3:5], 16)
    b = int(color[5:7], 16)
    rgb = (r, g, b)
    
    # Draw colored rectangle background
    draw.rectangle([0, 0, 400, 400], fill=rgb)
    
    # Draw white circle for product
    circle_radius = 80
    draw.ellipse([160, 80, 240, 160], fill='white')
    
    # Draw emoji in center (simplified - use text instead)
    try:
        # Try to use a system font
        font = ImageFont.truetype("arial.ttf", 80)
    except:
        # Fallback to default font
        font = ImageFont.load_default()
    
    # Draw emoji/text in center
    text = product['emoji']
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    x = (400 - text_width) // 2
    y = (200 - text_height) // 2
    draw.text((x, y), text, fill='black', font=font)
    
    # Draw product name at bottom
    try:
        font_name = ImageFont.truetype("arial.ttf", 24)
    except:
        font_name = ImageFont.load_default()
    
    name_text = product['name']
    bbox = draw.textbbox((0, 0), name_text, font=font_name)
    name_width = bbox[2] - bbox[0]
    name_x = (400 - name_width) // 2
    draw.text((name_x, 320), name_text, fill='white', font=font_name)
    
    # Save image
    filename = f"product_{product['id']}.png"
    filepath = os.path.join(media_dir, filename)
    img.save(filepath)
    print(f"✅ Created: {filename}")

print(f"\n🎉 All {len(products)} product images generated in media/products/")
print(f"📁 Location: {media_dir}")
