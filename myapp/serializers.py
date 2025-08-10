# Import Django REST Framework's serializers module for data conversion
from rest_framework import serializers
# Import Django's built-in User model for authentication
from django.contrib.auth.models import User
# Import our custom Note model from the current app
from .models import Note, Product

# UserSerializer: Converts User model data to/from JSON
class UserSerializer(serializers.ModelSerializer):
    # password: Special field that's write-only (never returned in responses)
    password = serializers.CharField(write_only=True)
    
    class Meta:
        # model: Specifies which Django model this serializer works with
        model = User
        # fields: Which model fields to include in serialization
        fields = ['id', 'username', 'email', 'password']
        # extra_kwargs: Additional configuration for specific fields
        extra_kwargs = {
            'password': {'write_only': True}  # Password never sent back to client
        }
    
    # Custom method to create a new user with proper password hashing
    def create(self, validated_data):
        # Use Django's create_user method instead of create to properly hash the password
        # create_user automatically handles password encryption
        user = User.objects.create_user(**validated_data)
        return user

# NoteSerializer: Converts Note model data to/from JSON
class NoteSerializer(serializers.ModelSerializer):
    # user: Read-only field that shows username instead of user ID
    user = serializers.ReadOnlyField(source='user.username')
    
    class Meta:
        # model: Specifies which Django model this serializer works with
        model = Note
        # fields: Which model fields to include in serialization
        fields = ['id', 'title', 'content', 'created_at', 'user']
        # read_only_fields: Fields that can't be modified by users
        read_only_fields = ['created_at', 'user']

# ProductSerializer: Converts Product model data to/from JSON
class ProductSerializer(serializers.ModelSerializer):
    # user: Read-only field that shows username instead of user ID
    user = serializers.ReadOnlyField(source='user.username')
    # category_display: Human-readable category name
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    
    class Meta:
        # model: Specifies which Django model this serializer works with
        model = Product
        # fields: Which model fields to include in serialization
        fields = [
            'id', 'name', 'description', 'price', 'category', 'category_display',
            'stock', 'is_active', 'created_at', 'updated_at', 'user'
        ]
        # read_only_fields: Fields that can't be modified by users
        read_only_fields = ['created_at', 'updated_at', 'user']
    
    # Custom validation: Ensure price is positive
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value
    
    # Custom validation: Ensure stock is non-negative
    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("Stock cannot be negative.")
        return value


