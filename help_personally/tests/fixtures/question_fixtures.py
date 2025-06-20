import pytest
from django.urls import reverse
# from backend.models import Question


@pytest.fixture
def url_question_list():
    return reverse('api:question_application-list')


@pytest.fixture
def question_data():
    return {
        'first_name': 'Тест',
        'last_name': 'тест',
        'middle_name': 'тест',
        'phone': '1234567780',
        'email': 'anton@mail.ru',
        'city': 'Москва',
        'question': 'тестовый вопрос?',
        'accept_confidential_policy': True,
    }


@pytest.fixture
def empty_field_data():
    return {
        # 'first_name':'Тест',
        'last_name': 'тест',
        'middle_name': 'тест',
        'phone': '1234567780',
        'email': 'anton@mail.ru',
        'city': 'Москва',
        'question': 'тестовый вопрос?',
        'accept_confidential_policy': True,
    }


# @pytest.fixture
# def str_question():
#     return Question.objects.create(
#         first_name='Тест',
#         last_name='Тестович',
#         question='Тестовый вопрос?'
#     )
#
#
# @pytest.fixture
# def create_question(question_data):
#     return Question.objects.create(**question_data)
