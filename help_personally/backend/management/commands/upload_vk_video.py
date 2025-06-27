from django.core.management.base import BaseCommand
from help_personally.settings import BASE_DIR
from backend.models import VkVideoLink
from django.core.files import File
import urllib.request


class Command(BaseCommand):
    help = 'Upload to the db from XL.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--amount', type=int, help='The number of string that should be created.'
        )
        parser.add_argument(
            '--drop',
            action='store_true',
            help='Delete all objects in table before upload new.',
        )

    def handle(self, *args, **kwargs):
        count = 0
        amount = kwargs['amount'] if kwargs['amount'] else 0
        if kwargs['drop']:
            rows = VkVideoLink.objects.all().delete()
            print('Удалено', rows[0], 'записей')
        with open(
            f'{BASE_DIR}/data/vk_videos.csv',
        ) as file1:
            for line in file1:
                count += 1
                if amount > 0 and count > amount:
                    break
                data = line.split(';')
                print(data[0], data[1], data[2], data[3], data[4], data[5], data[6])
                print('\n')
                (vk_video, _) = VkVideoLink.objects.get_or_create(
                    title=data[1],
                    link=data[3],
                    order=data[0],
                    uploaded_at=data[4],
                    count=data[5],
                )
                if vk_video.thumbnail_preview.name == '':
                    result = urllib.request.urlretrieve(data[2])
                    with open(result[0], 'rb') as f:
                        vk_video.thumbnail_preview.save(
                            f'{data[6]}.webp',
                            File(f),  # type:ignore
                        )
                    vk_video.save()
                print('Загружено: ', VkVideoLink.objects.count())
