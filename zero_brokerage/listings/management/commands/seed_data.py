from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from listings.models import Category


class Command(BaseCommand):
    help = 'Seed initial categories and create Yash Lomate superuser'

    def handle(self, *args, **kwargs):
        # Create superuser Yash Lomate
        if not User.objects.filter(username='yashlomate').exists():
            User.objects.create_superuser(
                username='yashlomate',
                email='yash@zerobrokerage.in',
                password='admin1234',
                first_name='Yash',
                last_name='Lomate'
            )
            self.stdout.write(self.style.SUCCESS('✅ Superuser "yashlomate" created (password: admin1234)'))
        else:
            self.stdout.write(self.style.WARNING('Superuser already exists.'))

        # Seed categories
        categories = [
            ('Mobiles & Tablets', '📱', 'mobiles-tablets'),
            ('Cars & Bikes', '🚗', 'cars-bikes'),
            ('Electronics', '💻', 'electronics'),
            ('Furniture', '🛋️', 'furniture'),
            ('Fashion', '👗', 'fashion'),
            ('Home & Kitchen', '🏠', 'home-kitchen'),
            ('Books & Hobbies', '📚', 'books-hobbies'),
            ('Sports & Fitness', '🏋️', 'sports-fitness'),
            ('Property', '🏗️', 'property'),
            ('Services', '🔧', 'services'),
            ('Pets', '🐾', 'pets'),
            ('Other', '🛒', 'other'),
        ]

        for name, icon, slug in categories:
            cat, created = Category.objects.get_or_create(
                slug=slug,
                defaults={'name': name, 'icon': icon}
            )
            if created:
                self.stdout.write(f'  + Category: {icon} {name}')

        self.stdout.write(self.style.SUCCESS('\n🎉 Zero Brokerage setup complete!'))
        self.stdout.write('Run: python manage.py runserver')
