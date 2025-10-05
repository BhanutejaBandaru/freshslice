
from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='home'),
    path('customers/', views.customers_view, name='customers'),
    path('api/products/', views.api_products, name='api_products'),
    path('api/orders/', views.api_orders, name='api_orders'),
]
