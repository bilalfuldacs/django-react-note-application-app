from django.db import models
from django.contrib.auth.models import User
# Create your models here.

# Note model for storing user notes
class Note(models.Model):
    # title: The title/heading of the note
    title = models.CharField(max_length=200)
    # content: The main text content of the note
    content = models.TextField()
    # created_at: Timestamp when the note was created (auto-set)
    created_at = models.DateTimeField(auto_now_add=True)
    # user: Foreign key to User model - each note belongs to one user
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    
    def __str__(self):
        return self.title

# Product model for e-commerce products
class Product(models.Model):
    # name: Product name (required, max 200 characters)
    name = models.CharField(max_length=200)
    # description: Detailed product description
    description = models.TextField()
    # price: Product price (decimal with 2 decimal places)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    # category: Product category (choices for better organization)
    CATEGORY_CHOICES = [
        ('electronics', 'Electronics'),
        ('clothing', 'Clothing'),
        ('books', 'Books'),
        ('home', 'Home & Garden'),
        ('sports', 'Sports'),
        ('other', 'Other'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    # stock: Available quantity in stock
    stock = models.PositiveIntegerField(default=0)
    # is_active: Whether product is available for purchase
    is_active = models.BooleanField(default=True)
    # created_at: When product was added to system
    created_at = models.DateTimeField(auto_now_add=True)
    # updated_at: When product was last modified
    updated_at = models.DateTimeField(auto_now=True)
    # user: Who created/manages this product
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products')
    
    def __str__(self):
        return self.name
    
    class Meta:
        # Order products by creation date (newest first)
        ordering = ['-created_at']



