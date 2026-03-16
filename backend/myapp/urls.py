from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.product_list, name='product-list'),
    path('cart/', views.cart_list, name='cart-list'),
    path('cart/add/', views.cart_add, name='cart-add'),
    path('cart/<int:pk>/update/', views.cart_update, name='cart-update'),
    path('cart/<int:pk>/remove/', views.cart_remove, name='cart-remove'),
]
