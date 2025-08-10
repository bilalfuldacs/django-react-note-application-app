# Import Django's render function (not used here but commonly imported)
from django.shortcuts import render
# Import Django's built-in User model for user management
from django.contrib.auth.models import User
# Import DRF's generic views and HTTP status codes
from rest_framework import generics, status
# Import DRF's Response class for sending JSON responses
from rest_framework.response import Response
# Import our custom serializers for data conversion
from .serializers import UserSerializer, NoteSerializer, ProductSerializer
# Import DRF's permission classes for access control
from rest_framework.permissions import IsAuthenticated, AllowAny
# Import our custom Note and Product models
from .models import Note, Product

# RegisterView: Handles user registration (signup)
class RegisterView(generics.CreateAPIView):
    # queryset: Defines the base dataset (all users) - required by DRF
    queryset = User.objects.all()
    # serializer_class: Specifies which serializer to use for data conversion
    serializer_class = UserSerializer
    # permission_classes: Who can access this view - [AllowAny] means no authentication required
    permission_classes = [AllowAny]
    
    # Custom post method to handle user registration with detailed error handling
    def post(self, request):
        # Create serializer instance with incoming request data
        serializer = UserSerializer(data=request.data)
        # Validate the data (username, email, password format, etc.)
        if serializer.is_valid():
            # Save the new user to database (calls UserSerializer.create())
            serializer.save()
            # Return success response with user data (password excluded due to write_only)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        # Return error response with validation errors if data is invalid
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# NoteListView: Separate view for listing notes (GET)
class NoteListView(generics.ListAPIView):
    # serializer_class: Use NoteSerializer for converting note data
    serializer_class = NoteSerializer
    # permission_classes: Require authentication - only logged-in users can access
    permission_classes = [IsAuthenticated]

    # get_queryset: Define which notes this view can access
    def get_queryset(self):
        # Return only notes that belong to the currently authenticated user
        # This ensures users can only see their own notes (data isolation)
        return Note.objects.filter(user=self.request.user).order_by('-created_at')

# NoteCreateView: Separate view for creating notes (POST)
class NoteCreateView(generics.CreateAPIView):
    # serializer_class: Use NoteSerializer for converting note data
    serializer_class = NoteSerializer
    # permission_classes: Require authentication - only logged-in users can access
    permission_classes = [IsAuthenticated]
    
    # perform_create: Custom logic when creating a new note
    def perform_create(self, serializer):
        # Automatically set the note's user to the currently authenticated user
        # This prevents users from creating notes for other users
        serializer.save(user=self.request.user)

# NoteDetailView: Separate view for individual note operations (GET, PUT, DELETE)
class NoteDetailView(generics.RetrieveUpdateDestroyAPIView):
    # serializer_class: Use NoteSerializer for converting note data
    serializer_class = NoteSerializer
    # permission_classes: Require authentication - only logged-in users can access
    permission_classes = [IsAuthenticated]
    
    # get_queryset: Define which notes this view can access
    def get_queryset(self):
        # Return only notes that belong to the currently authenticated user
        # This ensures users can only access their own notes (security)
        return Note.objects.filter(user=self.request.user)
    
    # perform_update: Custom logic when updating a note (optional override)
    def perform_update(self, serializer):
        # Update the note instance
        serializer.save()
    
    # perform_destroy: Custom logic when deleting a note (optional override)
    def perform_destroy(self, instance):
        # Delete the note instance from database
        instance.delete()

# ProductListView: List all products (GET)
class ProductListView(generics.ListAPIView):
    # serializer_class: Use ProductSerializer for converting product data
    serializer_class = ProductSerializer
    # permission_classes: Allow anyone to view products (no login required)
    permission_classes = [AllowAny]
    
    # get_queryset: Define which products this view can access
    def get_queryset(self):
        # Return only active products, ordered by creation date
        return Product.objects.filter(is_active=True).order_by('-created_at')

# ProductCreateView: Create new product (POST)
class ProductCreateView(generics.CreateAPIView):
    # serializer_class: Use ProductSerializer for converting product data
    serializer_class = ProductSerializer
    # permission_classes: Require authentication - only logged-in users can create products
    permission_classes = [IsAuthenticated]
    
    # perform_create: Custom logic when creating a new product
    def perform_create(self, serializer):
        # Automatically set the product's user to the currently authenticated user
        # This prevents users from creating products for other users
        serializer.save(user=self.request.user)

# ProductDetailView: Individual product operations (GET, PUT, DELETE)
class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    # serializer_class: Use ProductSerializer for converting product data
    serializer_class = ProductSerializer
    # permission_classes: Require authentication for all operations
    permission_classes = [IsAuthenticated]
    
    # get_queryset: Define which products this view can access
    def get_queryset(self):
        # Users can only access products they created
        return Product.objects.filter(user=self.request.user)
    
    # perform_update: Custom logic when updating a product
    def perform_update(self, serializer):
        # Update the product instance
        serializer.save()
    
    # perform_destroy: Custom logic when deleting a product
    def perform_destroy(self, instance):
        # Instead of actually deleting, mark as inactive (soft delete)
        instance.is_active = False
        instance.save()

# UserProductListView: List products created by the current user
class UserProductListView(generics.ListAPIView):
    # serializer_class: Use ProductSerializer for converting product data
    serializer_class = ProductSerializer
    # permission_classes: Require authentication - only logged-in users can see their products
    permission_classes = [IsAuthenticated]
    
    # get_queryset: Define which products this view can access
    def get_queryset(self):
        # Return only products created by the current user
        return Product.objects.filter(user=self.request.user).order_by('-created_at')
        