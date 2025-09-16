from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from django.db import transaction
from django.core.mail import send_mail
from django.conf import settings
import logging

from .models import Furniture, Order, OrderItem
from .serializers import (
    FurnitureSerializer, 
    OrderSerializer, 
    CreateOrderSerializer,
    OrderItemSerializer
)

logger = logging.getLogger(__name__)


class FurnitureListView(generics.ListAPIView):
    """Список всей мебели с фильтрацией по категории"""
    queryset = Furniture.objects.all()
    serializer_class = FurnitureSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['category']
    search_fields = ['name', 'category']


class FurnitureDetailView(generics.RetrieveAPIView):
    """Детальная информация о конкретном товаре"""
    queryset = Furniture.objects.all()
    serializer_class = FurnitureSerializer


class OrderListView(generics.ListAPIView):
    """Список заказов по email клиента"""
    serializer_class = OrderSerializer
    
    def get_queryset(self):
        email = self.request.query_params.get('email')
        if email:
            return Order.objects.filter(email=email)
        return Order.objects.none()


@api_view(['POST'])
def create_order(request):
    """Создание заказа"""
    serializer = CreateOrderSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    email = serializer.validated_data['email']
    furniture_ids = serializer.validated_data['furniture_ids']
    
    try:
        with transaction.atomic():
            # Получаем товары
            furniture_items = Furniture.objects.filter(id__in=furniture_ids)
            
            # Создаем заказ
            order = Order.objects.create(
                email=email,
                total_amount=0  # Будет рассчитано ниже
            )
            
            # Создаем товары в заказе и рассчитываем общую сумму
            total_amount = 0
            order_items = []
            
            for furniture in furniture_items:
                order_item = OrderItem.objects.create(
                    order=order,
                    furniture=furniture,
                    quantity=1,  # По умолчанию 1 штука
                    price=furniture.price
                )
                order_items.append(order_item)
                total_amount += furniture.price
            
            # Обновляем общую сумму заказа
            order.total_amount = total_amount
            order.save()
            
            # Логируем создание заказа
            logger.info(f"Создан заказ #{order.id} для {email} на сумму {total_amount}")
            
            # Отправляем email (опционально)
            try:
                send_order_email(order, order_items)
            except Exception as e:
                logger.error(f"Ошибка отправки email для заказа #{order.id}: {e}")
            
            # Возвращаем созданный заказ
            response_serializer = OrderSerializer(order)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
            
    except Exception as e:
        logger.error(f"Ошибка создания заказа: {e}")
        return Response(
            {'error': 'Ошибка создания заказа'}, 
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


def send_order_email(order, order_items):
    """Отправка email с деталями заказа"""
    if not hasattr(settings, 'EMAIL_HOST') or not settings.EMAIL_HOST:
        logger.info("Email не настроен, пропускаем отправку")
        return
    
    subject = f"Заказ #{order.id} создан"
    
    # Формируем список товаров
    items_text = "\n".join([
        f"- {item.furniture.name} ({item.furniture.category}) - {item.price}₽"
        for item in order_items
    ])
    
    message = f"""
Здравствуйте!

Ваш заказ #{order.id} успешно создан.

Детали заказа:
{items_text}

Общая сумма: {order.total_amount}₽
Дата создания: {order.created_at.strftime('%d.%m.%Y %H:%M')}

Спасибо за покупку!
    """
    
    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[order.email],
        fail_silently=False,
    )
