import pytest
import datetime
from django.urls import reverse


@pytest.fixture
def url_application_volunteer_list():
    """Возвращает URL-адрес для списка заявок волонтеров API."""
    print(reverse('api:application_volunteer-list'))
    return reverse('api:application_volunteer-list')


@pytest.fixture
def application_volunteer_data():
    """
    Предоставляет словарь с валидными данными для создания заявки волонтера.
    Используется в тестах для отправки POST-запросов на создание заявки волонтера.
    """
    return {
        'first_name': 'Вася',
        'last_name': 'Пупкин-Разумовскай',
        'middle_name': 'Иваныч',
        'phone': '+79113466666',
        'email': 'user@mail.ru',
        'city': 'Москва',
        'birth_date': '2002-06-05',
        'work': 'Олигарх',
        'previous_org': 'Газпром',
        'experience': 'Целыми днями считал деньги, выводил зарубеж - в офшоры;!',
        'accept_confidential_policy': 'true',
    }


@pytest.fixture
def application_volunteer_data_with_false_confident_policy(application_volunteer_data):
    """
    Предоставляет словарь с валидными данными для создания заявки волонтера, где
    поле соглашение с политикой конфиденциальности false
    Используется в тестах для отправки POST-запросов на создание .
    """
    application_volunteer_data['accept_confidential_policy'] = 'false'
    return application_volunteer_data


@pytest.fixture
def application_volunteer_data_with_b_day_less_18_years(application_volunteer_data):
    """
    Предоставляет словарь с валидными данными для создания заявки волонтера, где
    поле соглашение с политикой конфиденциальности false
    Используется в тестах для отправки POST-запросов на создание .
    """
    application_volunteer_data['birth_date'] = datetime.datetime.now()
    return application_volunteer_data


@pytest.fixture
def application_volunteer_data_with_wrong_format_phone_number(
    application_volunteer_data,
):
    """
    Предоставляет словарь с валидными данными для создания заявки волонтера, где
    поле соглашение с политикой конфиденциальности false
    Используется в тестах для отправки POST-запросов на создание .
    """
    application_volunteer_data['phone'] = '+7 911 332 26 68'
    return application_volunteer_data
