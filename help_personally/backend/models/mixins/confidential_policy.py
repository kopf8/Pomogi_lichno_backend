"""Миксин с полем согласия с политикой конфиденциальности."""

from django.db import models

from backend.validators import validate_accept_confidential_policy


class ConfidentialPolicyMixin(models.Model):
    """Миксин с полем согласия с политикой конфиденциальности."""

    accept_confidential_policy = models.BooleanField(
        default=False,
        verbose_name='Согласие с политикой конфиденциальности',
        help_text='Согласие с политикой конфиденциальности.',
        validators=[validate_accept_confidential_policy],
        null=False,
        blank=False,
    )

    class Meta:
        abstract = True
