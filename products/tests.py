from django.test import TestCase
from django.core.management import call_command
from rest_framework.test import APIClient

from .models import Product


class ProductApiTests(TestCase):
    def test_seeded_products_are_listed_by_api(self):
        Product.objects.create(
            name='Custom product',
            category='Other',
            description='A product added outside the seed data',
            price='1.00',
            stock=1,
        )
        call_command('seed_products')
        call_command('seed_products')

        response = APIClient().get('/api/products/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 25)
        self.assertIn('name', response.data[0])
        self.assertTrue(
            Product.objects.filter(name='Custom product').exists()
        )
