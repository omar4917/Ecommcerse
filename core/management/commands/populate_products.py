from django.core.management.base import BaseCommand
from products.models import Category, Product, Variation
import random

class Command(BaseCommand):
    help = 'Populate database with 30 products (no image download needed)'

    def handle(self, *args, **kwargs):
        self.stdout.write('Starting offline population script...')
        
        # Define Categories
        categories_data = {
            'Electronics': ['Laptop', 'Smartphone', 'Smartwatch', 'Headphones', 'Camera', 'Tablet'],
            'Fashion': ['T-Shirt', 'Jeans', 'Jacket', 'Dress', 'Sweater', 'Blazer'],
            'Home': ['Sofa', 'Dining Table', 'Bed Frame', 'Desk Lamp', 'Coffee Table', 'Bookshelf'],
            'Shoes': ['Running Shoes', 'Sneakers', 'Boots', 'Sandals', 'Loafers', 'High Heels'],
            'Watches': ['Luxury Watch', 'Sports Watch', 'Smart Watch', 'Chronograph', 'Dive Watch'],
        }

        cat_objs = {}
        for cat_name in categories_data.keys():
            c, created = Category.objects.get_or_create(category_name=cat_name, slug=cat_name.lower())
            cat_objs[cat_name] = c

        adjectives = ['Premium', 'Exclusive', 'Modern', 'Classic', 'Elegant', 'Pro', 'Smart', 'Elite', 'Luxury']
        colors = ['Red', 'Blue', 'Black', 'White', 'Gold', 'Silver', 'Green']
        sizes = ['S', 'M', 'L', 'XL', '40', '42', '44']
        
        total_products = 30
        created_count = 0
        
        for i in range(1, total_products + 1):
            cat_name = random.choice(list(categories_data.keys()))
            item_type = random.choice(categories_data[cat_name])
            
            name = f"{random.choice(adjectives)} {item_type} {random.randint(100, 999)}"
            slug = name.lower().replace(' ', '-')
            while Product.objects.filter(slug=slug).exists():
                slug = f"{slug}-{random.randint(1, 100)}"

            category = cat_objs[cat_name]
            price = round(random.uniform(49.99, 1499.99), 2)
            stock = random.randint(5, 50)
            
            try:
                product = Product.objects.create(
                    product_name=name,
                    slug=slug,
                    description=f'Experience the ultimate quality with our {name}. Designed for those who appreciate excellence. This premium product offers exceptional value and performance.',
                    price=price,
                    stock=stock,
                    is_available=True,
                    category=category,
                    image=''  # No image - template will show placeholder
                )
                
                # Add variations
                if cat_name in ['Fashion', 'Shoes']:
                    Variation.objects.create(product=product, variation_category='size', variation_value=random.choice(sizes))
                
                Variation.objects.create(product=product, variation_category='color', variation_value=random.choice(colors))
                
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'Created ({created_count}/{total_products}): {name}'))
                
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Failed to create {name}: {e}'))

        self.stdout.write(self.style.SUCCESS(f'Successfully created {created_count} products!'))
