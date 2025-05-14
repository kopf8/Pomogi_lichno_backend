from django.conf import settings
from django.db import models
from django.db.models.signals import pre_delete
from django.dispatch import receiver
from versatileimagefield.fields import VersatileImageField

from backend.constants import DOCUMENT_NAME_MAX_LENGTH


class Document(models.Model):
    """Учредительные документы."""

    name = models.CharField(
        verbose_name='Название документа', max_length=DOCUMENT_NAME_MAX_LENGTH
    )
    image = VersatileImageField(
        'Изображение документа', upload_to=settings.DOCUMENT_IMAGES_FOLDER
    )


@receiver(pre_delete, sender=Document)
def delete_document_images(sender, instance, **kwargs):
    """Удаляет изображения, связанные с удаляемым документом."""

    instance.image.delete_all_created_images()
    instance.image.delete(save=False)
