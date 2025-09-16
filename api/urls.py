from django.urls import path
from . import views

urlpatterns = [
    # Мебель
    path('furniture/', views.FurnitureListView.as_view(), name='furniture-list'),
    path('furniture/<int:pk>/', views.FurnitureDetailView.as_view(), name='furniture-detail'),
    
    # Заказы
    path('orders/', views.OrderListView.as_view(), name='order-list'),
    path('orders/create/', views.create_order, name='order-create'),
]
