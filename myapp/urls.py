from django.urls import path
from . import views

urlpatterns = [
    # User registration endpoint
    path("register/", views.RegisterView.as_view(), name="user-register"),
    
    # Notes endpoints - separate DRF views for each operation
    path("notes/", views.NoteListView.as_view(), name="notes-list"),  # GET (list notes)
    path("notes/create/", views.NoteCreateView.as_view(), name="notes-create"),  # POST (create note)
    path("notes/<int:pk>/", views.NoteDetailView.as_view(), name="note-detail"),  # GET, PUT, DELETE (specific note)
    
    # Product endpoints - full CRUD operations
    path("products/", views.ProductListView.as_view(), name="products-list"),  # GET (list all active products)
    path("products/create/", views.ProductCreateView.as_view(), name="products-create"),  # POST (create product)
    path("products/<int:pk>/", views.ProductDetailView.as_view(), name="product-detail"),  # GET, PUT, DELETE (specific product)
    path("products/my/", views.UserProductListView.as_view(), name="user-products"),  # GET (list user's own products)
]