import pytest
import datetime
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile


@pytest.fixture
def url_application_volunteer_list():
    """Возвращает URL-адрес для списка заявок волонтеров API."""
    print(reverse('api:application_volunteer-list'))
    return reverse('api:application_volunteer-list')


@pytest.fixture
def image_content():
    # Мини-гифка 1x1 px
    return (
        b'\x47\x49\x46\x38\x39\x61\x01\x00\x01\x00\x80\xff\x00'
        b'\xff\xff\xff\x00\x00\x00\x21\xf9\x04\x01\x0a\x00\x01'
        b'\x00\x2c\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02'
        b'\x44\x01\x00\x3b'
    )


@pytest.fixture
def avatar_image(image_content):
    return SimpleUploadedFile('avatar.gif', image_content, content_type='image/gif')


@pytest.fixture
def application_volunteer_data(avatar_image):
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
        'avatar': avatar_image,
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
