import os
import json

from django.core.management.base import BaseCommand
from django.utils.dateparse import parse_datetime
from django.conf import settings

from backend.models import Blog


class Command(BaseCommand):
    help = 'Загрузка блогов из JSON file'

    def handle(self, *args, **kwargs):
        json_path = os.path.join(settings.BASE_DIR, 'data', 'dummy_blogs.json')

        with open(json_path, encoding='utf-8') as file:
            data = json.load(file)

        for item in data:
            Blog.objects.update_or_create(
                id=int(item['id']),
                defaults={
                    'title': item['title'],
                    'image': item['image'],
                    'link': '',
                    'created_at': parse_datetime(item['created_at']),
                },
            )

        self.stdout.write(self.style.SUCCESS('Данные успешно загружены'))
