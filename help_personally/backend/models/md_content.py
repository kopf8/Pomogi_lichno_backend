from django.core.exceptions import PermissionDenied, ValidationError
from django.db import models
from mdeditor.fields import MDTextField
from backend.constants import ContentConstants
from backend.models.mixins import CreatedUpdatedMixin


class MDContent(CreatedUpdatedMixin):
    """
    Модель блоков с MarkDown разметкой
    В качестве primary key вместо числового ID используем
    slug - понятное имя блока.
    """

    title = models.CharField(
        default='',
        max_length=ContentConstants.MAX_LENGTH_TITLE,
        verbose_name='Заголовок',
        help_text='Для отображения заголовка на странице (опционально) \
                   и чтобы отличать блоки в админке',
    )

    slug = models.SlugField(
        max_length=ContentConstants.MAX_LENGTH_SLUG,
        verbose_name='Техническое название (латиницей)',
        help_text='Без пробелов и спецсимволов - для использования в адресной \
                   строке браузера',
        db_index=True,
        primary_key=True,
        unique=True,
    )

    text = MDTextField(
        verbose_name='Текст для отображения на странице',
        max_length=ContentConstants.MAX_LENGTH_TEXT,
        help_text='Контент в формате Markdown (должен быть уникальным)',
        unique=True,
    )

    class Meta:
        verbose_name = 'Текст на странице'
        verbose_name_plural = 'Текст на страницах'

    def __str__(self):
        return f'Slug "{self.slug}": "{self.text[:50]}..."'

    def clean(self):
        super().clean()

        if not self.slug:
            raise ValidationError({'slug': 'Укажите slug блока'})

        if (
            hasattr(self, '_state')
            and self._state.adding
            and MDContent.objects.filter(slug=self.slug).exists()
        ):
            raise ValidationError(
                {'slug': f'Блок со slug "{self.slug}" уже существует'}
            )

        if self.text and self.text.strip():
            existing_text = MDContent.objects.filter(text=self.text)
            if hasattr(self, '_state') and not self._state.adding:
                existing_text = existing_text.exclude(slug=self.slug)
            if existing_text.exists():
                duplicate_slug = existing_text.first().slug
                raise ValidationError(
                    {
                        'text': 'Введенный текст уже используется '
                        f'в блоке "{duplicate_slug}"'
                    }
                )

        if not self.title or not self.text:
            raise ValidationError('Поля title и text должны быть заполнены')

    def save(self, *args, **kwargs):
        if not self._state.adding and self.pk:
            try:
                original = MDContent.objects.get(pk=self.pk)
                if original.slug != self.slug:
                    raise ValidationError({'slug': 'Slug не может быть изменен'})
            except MDContent.DoesNotExist:
                pass

        self.full_clean()
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise PermissionDenied('Метод delete() запрещён для этого объекта')

    def delete_queryset(self, queryset):
        raise PermissionDenied('Метод delete() запрещён для всех объектов этой модели')
