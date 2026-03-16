import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'e_commerce.settings')
django.setup()

from myapp.models import Category, Product

cat, _ = Category.objects.get_or_create(name='Electronics')

products = [
    {'name': 'Wireless Headphones', 'price': '49.99', 'description': 'Over-ear noise cancelling headphones.', 'image': 'https://placehold.co/300x200?text=Headphones'},
    {'name': 'Mechanical Keyboard', 'price': '79.99', 'description': 'RGB backlit mechanical keyboard.', 'image': 'https://placehold.co/300x200?text=Keyboard'},
    {'name': 'USB-C Hub', 'price': '29.99', 'description': '7-in-1 USB-C multiport adapter.', 'image': 'https://placehold.co/300x200?text=USB+Hub'},
    {'name': 'Webcam HD', 'price': '59.99', 'description': '1080p HD webcam with built-in mic.', 'image': 'https://placehold.co/300x200?text=Webcam'},
    {'name': 'Portable SSD', 'price': '89.99', 'description': '500GB fast portable SSD.', 'image': 'https://placehold.co/300x200?text=SSD'},
    {'name': 'Smart Watch', 'price': '129.99', 'description': 'Fitness tracker with heart rate monitor.', 'image': 'https://placehold.co/300x200?text=Smart+Watch'},
]

for p in products:
    Product.objects.get_or_create(name=p['name'], defaults={**p, 'category': cat})

print(f"Seeded {len(products)} products.")
