"""Миксин с полями времени создания и изменения."""

from django.db import models  # type:ignore


class CreatedUpdatedMixin(models.Model):
    """Миксин с полями времени создания и изменения."""

    created_at = models.DateTimeField(
        verbose_name='Дата создания',
        auto_now_add=True,
        db_index=True,
    )
    updated_at = models.DateTimeField(
        verbose_name='Дата изменения',
        auto_now=True,
    )

    class Meta:
        abstract = True
