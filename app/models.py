from django.db import models
from django.contrib.auth.models import User

STATE_CHOICES = (
    ('Delhi', 'Delhi'),
    ('Uttar Pradesh', 'Uttar Pradesh'),
    ('Maharashtra', 'Maharashtra'),
    ('Karnataka', 'Karnataka'),
    ('Uttarakhand', 'Uttarakhand'),
    ('Haryana', 'Haryana'),
    ('Tamil Nadu', 'Tamil Nadu'),
    ('West Bengal', 'West Bengal'),
)

CATEGORY_CHOICES = (
    ('M', 'Mobile'),
    ('L', 'Laptop'),
    ('S', 'Shoes'),
    ('TW', 'Top Wear'),
    ('BW', 'Bottom Wear'),
)

STATUS_CHOICES = (
    ('Accepted', 'Accepted'),
    ('Packed', 'Packed'),
    ('On The Way', 'On The Way'),
    ('Delivered', 'Delivered'),
    ('Cancel', 'Cancel'),
)


class Customer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    locality = models.CharField(max_length=200)
    city = models.CharField(max_length=50)
    zipcode = models.IntegerField()
    state = models.CharField(choices=STATE_CHOICES, max_length=50)

    def __str__(self):
        return f"{self.name} ({self.city})"


class Product(models.Model):
    title = models.CharField(max_length=150)
    selling_price = models.FloatField()
    discounted_price = models.FloatField()
    description = models.TextField()
    brand = models.CharField(max_length=100)
    category = models.CharField(choices=CATEGORY_CHOICES, max_length=4)
    image_url = models.URLField(
        max_length=500,
        blank=True,
        default="https://via.placeholder.com/300x220?text=ShoppingHub+Product",
    )

    def __str__(self):
        return self.title


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.user.username} - {self.product.title} ({self.quantity})"

    @property
    def total_cost(self):
        return self.quantity * self.product.discounted_price


class OrderPlaced(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    ordered_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Accepted')

    @property
    def total_cost(self):
        return self.quantity * self.product.discounted_price
