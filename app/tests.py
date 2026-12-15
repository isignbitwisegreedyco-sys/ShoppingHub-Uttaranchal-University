from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Product, Customer, Cart, OrderPlaced


class ShoppingHubTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='ankush_test', email='ankush@example.com', password='StrongPass123!')
        self.product = Product.objects.create(
            title='Pixel 7 Pro 5G',
            selling_price=84999,
            discounted_price=69999,
            description='Flagship smartphone with Tensor G2.',
            brand='Google',
            category='M',
        )

    def test_public_pages_load(self):
        for name in ['home', 'aboutus', 'mobile', 'laptop', 'shoes', 'topWear', 'bottomWear', 'login', 'customerregistration']:
            resp = self.client.get(reverse(name))
            self.assertEqual(resp.status_code, 200)

    def test_search_products(self):
        resp = self.client.get(reverse('home'), {'q': 'Pixel'})
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Pixel 7 Pro 5G')

    def test_product_detail(self):
        resp = self.client.get(reverse('product-detail', args=[self.product.id]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Pixel 7 Pro 5G')

    def test_authenticated_cart_and_checkout_flow(self):
        self.client.force_login(self.user)
        # Add to cart
        resp = self.client.get(reverse('add-to-cart'), {'prod_id': self.product.id})
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(Cart.objects.filter(user=self.user).count(), 1)

        # Add address
        customer = Customer.objects.create(
            user=self.user,
            name='Ankush Kushwaha',
            locality='Civil Lines',
            city='Kanpur',
            zipcode=208001,
            state='Uttar Pradesh',
        )

        # Checkout page
        resp = self.client.get(reverse('checkout'))
        self.assertEqual(resp.status_code, 200)

        # Complete payment
        resp = self.client.get(reverse('paymentdone'), {'custid': customer.id})
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(Cart.objects.filter(user=self.user).count(), 0)
        self.assertEqual(OrderPlaced.objects.filter(user=self.user).count(), 1)
