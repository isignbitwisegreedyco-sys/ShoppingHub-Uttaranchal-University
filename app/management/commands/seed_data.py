from django.core.management.base import BaseCommand
from app.models import Product


class Command(BaseCommand):
    help = 'Seeds initial demo products for ShoppingHub'

    def handle(self, *args, **kwargs):
        samples = [
            ('Pixel 7 Pro 5G', 84999, 69999, 'Flagship smartphone with Tensor G2 and pro triple camera.', 'Google', 'M'),
            ('Galaxy S24 Ultra', 129999, 114999, 'Titanium frame, 200MP camera, S-Pen included.', 'Samsung', 'M'),
            ('MacBook Air M1', 99900, 79900, '13-inch Retina display, Apple M1 chip, 8GB RAM, 256GB SSD.', 'Apple', 'L'),
            ('ThinkPad X1 Carbon', 145000, 122000, 'Ultralight business laptop with Intel Core i7.', 'Lenovo', 'L'),
            ('Air Zoom Pegasus 40', 11895, 8999, 'Responsive daily running shoes with React foam.', 'Nike', 'S'),
            ('Ultraboost Light', 15999, 11999, 'Lightweight cushioned sneakers for all-day comfort.', 'Adidas', 'S'),
            ('Classic Cotton Crew T-Shirt', 1299, 699, '100% combed cotton breathable everyday tee.', 'Levi\'s', 'TW'),
            ('Slim Fit Stretch Jeans', 2999, 1899, 'Mid-rise dark wash stretch denim jeans.', 'Pepe Jeans', 'BW'),
        ]
        created_count = 0
        for title, sp, dp, desc, brand, cat in samples:
            _, created = Product.objects.get_or_create(
                title=title,
                defaults={
                    'selling_price': sp,
                    'discounted_price': dp,
                    'description': desc,
                    'brand': brand,
                    'category': cat,
                }
            )
            if created:
                created_count += 1
        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {created_count} products.'))
