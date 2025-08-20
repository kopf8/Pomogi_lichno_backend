import os
from io import BytesIO

from django.core.files.base import ContentFile
from django.conf import settings
from django.db import models
from django.dispatch import receiver
from django.db.models.signals import pre_save, post_delete
from PIL import Image

from backend.constants import DocumentConst
from backend.validators import validate_file_type


def upload_to(instance, filename):
    return f'{settings.DOCUMENT_IMAGES_FOLDER}/{filename}'


class Document(models.Model):
    """Учредительные документы Фонда."""

    name = models.CharField(
        'Название документа', max_length=DocumentConst.DOCUMENT_NAME_MAX_LENGTH
    )
    label = models.CharField(
        'Тип документа',
        null=True,
        blank=True,
        unique=True,
        default=None,
        choices=DocumentConst.LABEL_CHOICES,
        help_text=DocumentConst.HELP_TEXT_LABEL,
    )
    show_on_docs_page = models.BooleanField(
        'Отображать на странице "Документы"',
        default=True,
        help_text=DocumentConst.HELP_TEXT_SHOW,
    )
    original_file = models.FileField(
        'Файл',
        upload_to=upload_to,
        validators=[validate_file_type],
        help_text='Файл документа',
    )
    thumbnail = models.ImageField(
        'Превью', upload_to=settings.DOCUMENT_THUMBNAILS_FOLDER, blank=True
    )

    class Meta:
        verbose_name = 'Документ'
        verbose_name_plural = 'Документы'
        constraints = [
            models.UniqueConstraint(
                fields=['label'],
                condition=~models.Q(label='') & ~models.Q(label__isnull=True),
                name='unique_label_when_not_empty',
            )
        ]

    def __str__(self):
        return self.name

    def is_image(self):
        """Проверяет, является ли файл изображением."""
        if not self.original_file:
            return False
        image_extensions = (
            'jpg',
            'jpeg',
            'png',
            'gif',
            'bmp',
            'webp',
        )
        file_extension = self.original_file.name.split('.')[-1].lower()
        return file_extension in image_extensions

    def is_pdf(self):
        """Проверяет, является ли файл PDF."""
        if not self.original_file:
            return False
        return self.original_file.name.lower().endswith('.pdf')

    def create_thumbnail(self):
        """Создает превью на основе исходного изображения."""
        if not self.is_image():
            return
        try:
            img = Image.open(self.original_file)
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
                    f'{self.original_file.name}',
                    ContentFile(thumb_io.getvalue()),
                    save=False,
                )
        except Exception as e:
            print(f'Ошибка создания превью для {self.name}: {e}')


@receiver(pre_save, sender=Document)
def generate_thumbnail(sender, instance, **kwargs):
    # Пропускаем, если это raw-сохранение (часто используется в loaddata)
    if kwargs.get('raw', False):
        return

    # Проверяем, что файл существует и доступен
    if (
        instance.original_file
        and hasattr(instance.original_file, 'path')
        and os.path.exists(instance.original_file.path)
        and (
            not instance.pk
            or instance.original_file
            != sender.objects.get(pk=instance.pk).original_file
        )
    ):
        instance.create_thumbnail()


@receiver(post_delete, sender=Document)
def delete_image_files(sender, instance, **kwargs):
    if instance.original_file and os.path.isfile(instance.original_file.path):
        os.remove(instance.original_file.path)

    if instance.thumbnail and os.path.isfile(instance.thumbnail.path):
        os.remove(instance.thumbnail.path)
