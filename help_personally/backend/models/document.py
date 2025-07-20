import os
from io import BytesIO
from django.core.files.base import ContentFile
from django.conf import settings
from django.db import models
from django.dispatch import receiver
from django.db.models.signals import pre_save, post_delete
from PIL import Image

from backend.constants import DocumentConst


def upload_to(instance, filename):
    return f'{settings.DOCUMENT_IMAGES_FOLDER}/{filename}'


class Document(models.Model):
    """Учредительные документы."""

    name = models.CharField(
        'Название документа', max_length=DocumentConst.DOCUMENT_NAME_MAX_LENGTH
    )
    original_image = models.ImageField('Изображение', upload_to=upload_to)
    thumbnail = models.ImageField(
        'Превью', upload_to=settings.DOCUMENT_THUMBNAILS_FOLDER, blank=True
    )

    class Meta:
        verbose_name = 'Документ'
        verbose_name_plural = 'Документы'

    def __str__(self):
        return self.name

    def create_thumbnail(self):
        """Создает превью на основе исходного изображения."""
        img = Image.open(self.original_image)
        img.thumbnail(
            (
                DocumentConst.DOCUMENT_THUMBNAIL_MAX_WIDTH,
                DocumentConst.DOCUMENT_THUMBNAIL_MAX_HEIGHT,
            )
        )

        with BytesIO() as thumb_io:
            save_format = (
                img.format or DocumentConst.DOCUMENT_THUMBNAIL_DEFAULT_EXTENSION
            )
            save_kwargs = {'format': save_format}

            img.save(thumb_io, **save_kwargs)

            self.thumbnail.save(
                f'{self.original_image.name}_thumbnail',
                ContentFile(thumb_io.getvalue()),
                save=False,
            )


@receiver(pre_save, sender=Document)
def generate_thumbnail(sender, instance, **kwargs):
    if (
        not instance.pk
        or instance.original_image != sender.objects.get(pk=instance.pk).original_image
    ):
        instance.create_thumbnail()


@receiver(post_delete, sender=Document)
def delete_image_files(sender, instance, **kwargs):
    if instance.original_image and os.path.isfile(instance.original_image.path):
        os.remove(instance.original_image.path)

    if instance.thumbnail and os.path.isfile(instance.thumbnail.path):
        os.remove(instance.thumbnail.path)
