"""Миксин с полем согласия с политикой конфиденциальности."""

from django.db import models  # type:ignore


class ConfidentialPolicyMixin(models.Model):
    """Миксин с полем согласия с политикой конфиденциальности."""

    accept_confidential_policy = models.BooleanField(
        default=False,
        verbose_name='Согласие с политикой конфиденциальности',
        help_text='Согласие с политикой конфиденциальности.',
    )

    class Meta:
        abstract = True
