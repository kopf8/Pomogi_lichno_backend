from django.db import models
from backend.models.mixins import UserFieldsMixin, ConfidentialPolicyMixin


class Question(UserFieldsMixin, ConfidentialPolicyMixin):
    """
    Модель для хранения вопросов пользователей.
    """

    first_name = models.CharField('Имя', max_length=255, blank=False)
    last_name = models.CharField('Фамилия', max_length=255, blank=False)
    phone = models.CharField('Телефон', max_length=20, unique=False, blank=False)
    email = models.EmailField('Email', blank=False, unique=False)
    city = models.CharField('Город', max_length=255, blank=False)

    question = models.TextField(verbose_name='Ваш вопрос')

    class Meta:
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'

    def __str__(self):
        return f'{self.first_name} {self.last_name}: {self.question[:50]}'
