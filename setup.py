import os
import sys
import shutil
import subprocess
import django

def run_command(cmd):
    print(f"\n>>> {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print(result.stderr)
    return result

def setup():
    print("="*60)
    print("WAREHOUSE API - SIMPLE SETUP")
    print("="*60)
    
    # Delete database
    if os.path.exists('db.sqlite3'):
        os.remove('db.sqlite3')
        print("✅ Deleted database")
    
    # Delete migrations
    for app in ['accounts', 'inventory', 'audit']:
        migrations_dir = f'apps/{app}/migrations'
        if os.path.exists(migrations_dir):
            shutil.rmtree(migrations_dir)
        os.makedirs(migrations_dir)
        with open(f'{migrations_dir}/__init__.py', 'w') as f:
            f.write('')
        print(f"✅ Reset migrations for {app}")
    
    # Create and apply migrations
    print("\n📦 Creating migrations...")
    run_command('python manage.py makemigrations accounts inventory audit')
    
    print("\n🔄 Applying migrations...")
    run_command('python manage.py migrate')
    
    # Create superuser using a simple method
    print("\n👤 Creating users...")
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'warehouse_api.settings')
    django.setup()
    
    from django.contrib.auth import get_user_model
    User = get_user_model()
    
    # Create admin
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@warehouse.com', 'admin123')
        print("✅ Admin created: admin/admin123")
    
    # Create staff
    if not User.objects.filter(username='staff').exists():
        staff = User.objects.create_user('staff', 'staff@warehouse.com', 'staff123')
        staff.role = 'staff'
        staff.save()
        print("✅ Staff created: staff/staff123")
    
    # Create sample data
    print("\n📦 Creating sample data...")
    from apps.inventory.models import Category, Product
    admin = User.objects.get(username='admin')
    
    categories = [
        {'name': 'Electronics', 'description': 'Electronic devices'},
        {'name': 'Furniture', 'description': 'Office and home furniture'},
    ]
    
    for cat in categories:
        Category.objects.get_or_create(name=cat['name'], defaults=cat)
    
    products = [
        {'name': 'Wireless Mouse', 'sku': 'WM-001', 'category': 'Electronics', 'price': 29.99, 'quantity': 100},
        {'name': 'Keyboard', 'sku': 'KB-001', 'category': 'Electronics', 'price': 89.99, 'quantity': 50},
        {'name': 'Office Chair', 'sku': 'OC-001', 'category': 'Furniture', 'price': 199.99, 'quantity': 30},
        {'name': 'Desk Lamp', 'sku': 'DL-001', 'category': 'Furniture', 'price': 39.99, 'quantity': 75},
    ]
    
    for p in products:
        category = Category.objects.get(name=p['category'])
        Product.objects.get_or_create(
            sku=p['sku'],
            defaults={
                'name': p['name'],
                'category': category,
                'price': p['price'],
                'quantity': p['quantity'],
                'min_quantity': 5,
                'location': 'A1',
                'created_by': admin,
                'updated_by': admin
            }
        )
    print("✅ Sample data created")
    
    print("\n" + "="*60)
    print("✅ SETUP COMPLETE!")
    print("="*60)
    print("\n🔑 Login Credentials:")
    print("  Admin: admin / admin123")
    print("  Staff: staff / staff123")
    print("\n🌐 Access:")
    print("  Swagger: http://localhost:8000/swagger/")
    print("  ReDoc: http://localhost:8000/redoc/")
    print("  Admin: http://localhost:8000/admin/")
    print("\n" + "="*60)
    
    # Start server
    print("\n🚀 Starting server...")
    run_command('python manage.py runserver')

if __name__ == "__main__":
    setup()