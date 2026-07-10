import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'warehouse_api.settings')
django.setup()

from apps.accounts.models import User
from apps.inventory.models import Category, Product
from django.db import IntegrityError

def create_test_data():
    try:
        # Create admin user
        admin, admin_created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@warehouse.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'role': 'admin',
                'is_superuser': True,
                'is_staff': True
            }
        )
        if admin_created:
            admin.set_password('admin123')
            admin.save()
            print("Created admin user")
        else:
            print("Admin user already exists")
        
        # Create staff user
        staff, staff_created = User.objects.get_or_create(
            username='staff',
            defaults={
                'email': 'staff@warehouse.com',
                'first_name': 'Staff',
                'last_name': 'User',
                'role': 'staff'
            }
        )
        if staff_created:
            staff.set_password('staff123')
            staff.save()
            print("Created staff user")
        else:
            print("Staff user already exists")
        
        # Create categories
        electronics, _ = Category.objects.get_or_create(
            name='Electronics',
            defaults={'description': 'Electronic devices and components'}
        )
        print(f"Created/Found category: {electronics.name}")
        
        furniture, _ = Category.objects.get_or_create(
            name='Furniture',
            defaults={'description': 'Office and home furniture'}
        )
        print(f"Created/Found category: {furniture.name}")
        
        # Create products
        products = [
            {
                'name': 'Wireless Mouse',
                'sku': 'WM-001',
                'description': 'Ergonomic wireless mouse with USB receiver',
                'category': electronics,
                'price': 29.99,
                'quantity': 100,
                'min_quantity': 20,
                'max_quantity': 200,
                'location': 'A1-B2'
            },
            {
                'name': 'Mechanical Keyboard',
                'sku': 'MK-002',
                'description': 'RGB mechanical keyboard with blue switches',
                'category': electronics,
                'price': 89.99,
                'quantity': 50,
                'min_quantity': 10,
                'max_quantity': 100,
                'location': 'A1-B3'
            },
            {
                'name': 'Office Chair',
                'sku': 'OC-003',
                'description': 'Ergonomic office chair with lumbar support',
                'category': furniture,
                'price': 199.99,
                'quantity': 30,
                'min_quantity': 5,
                'max_quantity': 50,
                'location': 'B2-C1'
            },
            {
                'name': 'Desk Lamp',
                'sku': 'DL-004',
                'description': 'LED desk lamp with adjustable brightness',
                'category': furniture,
                'price': 39.99,
                'quantity': 75,
                'min_quantity': 15,
                'max_quantity': 150,
                'location': 'B2-C2'
            }
        ]
        
        for product_data in products:
            product, created = Product.objects.get_or_create(
                sku=product_data['sku'],
                defaults={
                    'name': product_data['name'],
                    'description': product_data['description'],
                    'category': product_data['category'],
                    'price': product_data['price'],
                    'quantity': product_data['quantity'],
                    'min_quantity': product_data['min_quantity'],
                    'max_quantity': product_data['max_quantity'],
                    'location': product_data['location'],
                    'created_by': admin,
                    'updated_by': admin
                }
            )
            if created:
                print(f"Created product: {product.name}")
            else:
                print(f"Product already exists: {product.name}")
        
        print("\n" + "="*50)
        print("Test data summary:")
        print(f"Users: {User.objects.count()}")
        print(f"Categories: {Category.objects.count()}")
        print(f"Products: {Product.objects.count()}")
        print("="*50)
        print("\nLogin credentials:")
        print("Admin: admin/admin123")
        print("Staff: staff/staff123")
        
    except Exception as e:
        print(f"Error creating test data: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_test_data()