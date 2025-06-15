import os
import json
from django.db import migrations


def create_requisites_data(apps, schema_editor):
    Requisites = apps.get_model('backend', 'Requisites')
    project_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    file_path = os.path.join(project_dir, 'data', 'requisites.json')

    with open(file_path, 'r', encoding='utf-8') as file:
        requisites = json.load(file)

    Requisites.objects.get_or_create(
        inn=requisites['inn'],
        defaults={
            'name': requisites['name'],
            'kpp': requisites['kpp'],
            'ogrn': requisites['ogrn'],
            'current_account': requisites['current_account'],
            'bik': requisites['bik'],
            'executive_director': requisites['executive_director'],
            'email': requisites['email'],
            'correspondent_account': requisites['correspondent_account'],
            'address': requisites['address'],
        }
    )


class Migration(migrations.Migration):
    dependencies = [
        ('backend', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_requisites_data),
    ]
