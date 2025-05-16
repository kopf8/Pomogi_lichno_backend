import versatileimagefield.fields
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('backend', '0002_data_requisites_migrations'),
    ]

    operations = [
        migrations.CreateModel(
            name='Document',
            fields=[
                (
                    'id',
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name='ID',
                    ),
                ),
                (
                    'name',
                    models.CharField(max_length=40, verbose_name='Название документа'),
                ),
                (
                    'image',
                    versatileimagefield.fields.VersatileImageField(
                        upload_to='document_images/',
                        verbose_name='Изображение документа',
                    ),
                ),
            ],
        ),
    ]
