from django.core.management.base import BaseCommand
from api.models import Furniture


class Command(BaseCommand):
    help = 'Загружает примеры мебели в базу данных'

    def handle(self, *args, **options):
        sample_furniture = [
            {'name': 'Деревянный обеденный стол', 'price': 25000, 'category': 'стол'},
            {'name': 'Офисное кресло', 'price': 12000, 'category': 'стул'},
            {'name': 'Угловой диван', 'price': 55000, 'category': 'диван'},
            {'name': 'Книжный шкаф', 'price': 18000, 'category': 'шкаф'},
            {'name': 'Компьютерный стол', 'price': 15000, 'category': 'стол'},
            {'name': 'Кресло-качалка', 'price': 22000, 'category': 'стул'},
            {'name': 'Двуспальная кровать', 'price': 35000, 'category': 'кровать'},
            {'name': 'Тумба под ТВ', 'price': 8000, 'category': 'тумба'},
            {'name': 'Стул для кухни', 'price': 5000, 'category': 'стул'},
            {'name': 'Журнальный столик', 'price': 12000, 'category': 'стол'},
        ]

        created_count = 0
        for item in sample_furniture:
            furniture, created = Furniture.objects.get_or_create(
                name=item['name'],
                defaults={
                    'price': item['price'],
                    'category': item['category']
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Создана мебель: {furniture.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Создано {created_count} новых товаров')
        )
