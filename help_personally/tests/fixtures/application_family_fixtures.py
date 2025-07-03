import pytest
from django.urls import reverse


@pytest.fixture
def url_application_family_list():
    """Возвращает URL-адрес для списка заявки семьи API."""
    print(reverse('api:application_family-list'))
    return reverse('api:application_family-list')


@pytest.fixture
def application_family_data():
    """
    Предоставляет словарь с валидными данными для создания заявки семьи.
    Используется в тестах для отправки POST-запросов на создание заявки семьи.
    """
    return {
        'first_name': 'Имя',
        'last_name': 'Фамилия-моя-двойная-через-тире',
        'middle_name': 'Возможно',
        'phone': '+79113466666',
        'email': 'user@mail.ru',
        'city': 'Москва',
        'district': 'П-посадский район, Моск.обл.',
        'address': 'Съезжинский пер., д.5, с.2, оф.4',
        'situation': 'string, еще одна. Стринга - : еще и "что-то в Кавычках"',
        'status': 'new_in',
        'accept_confidential_policy': 'true',
    }


@pytest.fixture
def application_family_data_with_false_confident_policy(application_family_data):
    """
    Предоставляет словарь с валидными данными для создания заявки семьи, где
    поле сошлашение с политикой конфиденциальности false
    Используется в тестах для отправки POST-запросов на создание заявки семьи.
    """
    application_family_data['accept_confidential_policy'] = 'false'
    return application_family_data


@pytest.fixture
def application_family_data_with_wrong_format_phone_number(
    application_family_data,
):
    """
    Предоставляет словарь с валидными данными для создания заявки волонтера, где
    поле соглашение с политикой конфиденциальности false
    Используется в тестах для отправки POST-запросов на создание .
    """
    application_family_data['phone'] = '+7 911 332 26 68'
    return application_family_data
