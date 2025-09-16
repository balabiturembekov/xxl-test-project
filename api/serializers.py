from rest_framework import serializers
from .models import Furniture, Order, OrderItem


class FurnitureSerializer(serializers.ModelSerializer):
    """Сериализатор для модели мебели"""
    
    class Meta:
        model = Furniture
        fields = ['id', 'name', 'price', 'category', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class OrderItemSerializer(serializers.ModelSerializer):
    """Сериализатор для товаров в заказе"""
    furniture_name = serializers.CharField(source='furniture.name', read_only=True)
    furniture_category = serializers.CharField(source='furniture.category', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'furniture', 'furniture_name', 'furniture_category', 'quantity', 'price']
        read_only_fields = ['id', 'price']


class OrderSerializer(serializers.ModelSerializer):
    """Сериализатор для заказа"""
    items = OrderItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'email', 'total_amount', 'created_at', 'updated_at', 'items']
        read_only_fields = ['id', 'total_amount', 'created_at', 'updated_at', 'items']


class CreateOrderSerializer(serializers.Serializer):
    """Сериализатор для создания заказа"""
    email = serializers.EmailField()
    furniture_ids = serializers.ListField(
        child=serializers.IntegerField(),
        min_length=1,
        help_text="Список ID товаров для заказа"
    )
    
    def validate_furniture_ids(self, value):
        """Проверяем, что все товары существуют"""
        existing_furniture = Furniture.objects.filter(id__in=value).values_list('id', flat=True)
        missing_ids = set(value) - set(existing_furniture)
        
        if missing_ids:
            raise serializers.ValidationError(
                f"Товары с ID {list(missing_ids)} не найдены"
            )
        return value
