import pytest
from django.urls import reverse
from backend.models import Question


@pytest.fixture
def url_question_list():
    """Возвращает URL-адрес для списка вопросов API."""
    return reverse('api:question_application-list')


@pytest.fixture
def question_data():
    """
    Предоставляет словарь с валидными данными для создания вопроса.
    Используется в тестах для отправки POST-запросов на создание вопроса.
    """
    return {
        'first_name': 'Тест',
        'last_name': 'тест',
        'middle_name': 'тест',
        'phone': '+79104366339',
        'email': 'anton@mail.ru',
        'city': 'Москва',
        'question': 'тестовый вопрос?',
        'accept_confidential_policy': True,
    }


@pytest.fixture
def empty_field_data():
    """
    Предоставляет словарь с отсутствующим обязательным полем (например first_name).
    """
    return {
        # 'first_name':'Тест',
        'last_name': 'тест',
        'middle_name': 'тест',
        'phone': '+79104366339',
        'email': 'anton@mail.ru',
        'city': 'Москва',
        'question': 'тестовый вопрос?',
        'accept_confidential_policy': True,
    }


@pytest.fixture
def str_question():
    """
    Создает и возвращает экземпляр модели Question с заданными данными.
    """
    return Question.objects.create(
        first_name='Тест',
        last_name='Тестович',
        question='Тестовый вопрос?',
        accept_confidential_policy=True,
    )


@pytest.fixture
def create_question(question_data):
    """
    Создает и возвращает экземпляр модели Question на основе переданных данных.
    """
    return Question.objects.create(**question_data)
