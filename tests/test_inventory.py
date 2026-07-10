from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from apps.inventory.models import Category, Product

User = get_user_model()

class ProductAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.admin_user = User.objects.create_user(
            username='admin',
            password='admin123',
            role='admin'
        )
        self.staff_user = User.objects.create_user(
            username='staff',
            password='staff123',
            role='staff'
        )
        self.category = Category.objects.create(name='Electronics')
        
        # Get JWT token
        response = self.client.post('/api/token/', {
            'username': 'admin',
            'password': 'admin123'
        })
        self.token = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.token}')
    
    def test_create_product(self):
        data = {
            'name': 'Test Product',
            'sku': 'TP-001',
            'category': self.category.id,
            'price': 99.99,
            'quantity': 50,
            'location': 'A1'
        }
        response = self.client.post('/api/products/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 1)
    
    def test_list_products(self):
        Product.objects.create(
            name='Product 1',
            sku='P1-001',
            category=self.category,
            quantity=10
        )
        response = self.client.get('/api/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_update_quantity(self):
        product = Product.objects.create(
            name='Test Product',
            sku='TP-002',
            category=self.category,
            quantity=10
        )
        response = self.client.post(f'/api/products/{product.id}/update_quantity/', {
            'quantity': 25,
            'reason': 'Restocking'
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        product.refresh_from_db()
        self.assertEqual(product.quantity, 25)
    
    def test_search_product(self):
        Product.objects.create(
            name='Wireless Mouse',
            sku='WM-001',
            category=self.category,
            quantity=10
        )
        Product.objects.create(
            name='Keyboard',
            sku='KB-001',
            category=self.category,
            quantity=5
        )
        response = self.client.get('/api/products/?search=mouse')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)