from django.core.management.base import BaseCommand
from products.models import Category, Product, Variation
from django.contrib.auth.models import User
from accounts.models import UserProfile

class Command(BaseCommand):
    help = 'Load test data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating test data...')
        
        # Create Superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin1234')
            self.stdout.write('Superuser created: admin/admin1234')

        # Create Categories
        cat_dress, _ = Category.objects.get_or_create(category_name='Dresses', slug='dresses')
        cat_shoes, _ = Category.objects.get_or_create(category_name='Shoes', slug='shoes')
        
        # Create Products
        # Note: In real setup, you should place Placeholders in media/photos/products
        # For test data, we just assume they exist or leave empty, but accessing .url on empty image raises error.
        # We will use a safe approach by checking if image exists in template, OR assigning a default here if possible.
        # Since we can't easily upload files here without them existing, best fix is to fix the template to handle missing images.
        
        prod1, _ = Product.objects.get_or_create(
             product_name='Red Summer Dress',
             slug='red-summer-dress',
             description='Beautiful red dress for summer.',
             price=49.99,
             stock=100,
             is_available=True,
             category=cat_dress
        )
        
        prod2, _ = Product.objects.get_or_create(
             product_name='Blue Running Shoes',
             slug='blue-running-shoes',
             description='Comfortable running shoes.',
             price=89.99,
             stock=50,
             is_available=True,
             category=cat_shoes
        )

        # Create Variations
        # Red Dress Variations
        Variation.objects.get_or_create(product=prod1, variation_category='size', variation_value='S')
        Variation.objects.get_or_create(product=prod1, variation_category='size', variation_value='M')
        Variation.objects.get_or_create(product=prod1, variation_category='color', variation_value='Red')
        
        # Blue Shoes Variations
        Variation.objects.get_or_create(product=prod2, variation_category='size', variation_value='42')
        Variation.objects.get_or_create(product=prod2, variation_category='color', variation_value='Blue')

        self.stdout.write('Test data created successfully.')
