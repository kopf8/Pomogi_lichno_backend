import os
from django.db import migrations
from django.conf import settings


def create_documents_data(apps, schema_editor):
    Document = apps.get_model('backend', 'Document')

    for file in os.listdir(settings.DOCUMENT_IMAGES_FOLDER):
        if file.endswith(('.jpg', '.jpeg', '.png')):
            path = os.path.join(settings.DOCUMENT_IMAGES_FOLDER, file)
            name = os.path.splitext(file)[0]
            Document.objects.get_or_create(name=name, image=path)


class Migration(migrations.Migration):
    dependencies = [
        ('backend', '0003_document'),
    ]

    operations = [migrations.RunPython(create_documents_data)]
