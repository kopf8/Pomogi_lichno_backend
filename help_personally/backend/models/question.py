from django.db import models
from backend.models.mixins import UserFieldsMixin, ConfidentialPolicyMixin


class Question(UserFieldsMixin, ConfidentialPolicyMixin):
    """
    Модель для хранения вопросов пользователей.
    """

    first_name = models.CharField(blank=False)
    last_name = models.CharField(blank=False)
    phone = models.CharField(unique=False, blank=False)
    email = models.EmailField(blank=False, unique=False)
    city = models.CharField(blank=False)

    question = models.TextField(verbose_name='Ваш вопрос')

    class Meta:
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'

    def __str__(self):
        return f'{self.first_name} {self.last_name}: {self.question[:50]}'
