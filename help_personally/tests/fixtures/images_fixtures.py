import pytest
from PIL import Image
import tempfile

from backend.models import FamilyCard, FamilyRequest
from tests.constants import (
    SMALL_IMAGE_HEIGHT,
    SMALL_IMAGE_WIDTH,
    BIG_IMAGE_HEIGHT,
    BIG_IMAGE_WIDTH,
)


@pytest.fixture
def family_card(db):
    """
    Создаёт тестовую семью и пользователя для тестов.
    """
    family = FamilyCard.objects.create(
        family_name='Тестовая семья',
    )
    return family


@pytest.fixture
def big_temp_image():
    """
    Создаёт временный файл большой картинки для тестов.
    Размер используется в тесте test_images.py.
    """
    with tempfile.NamedTemporaryFile(suffix='.png') as temp_file:
        img = Image.new('RGB', (BIG_IMAGE_WIDTH, BIG_IMAGE_HEIGHT), color='red')
        img.save(temp_file, format='PNG')
        temp_file.seek(0)
        yield temp_file


@pytest.fixture
def family_request(family_card):
    """
    Создает тестовый запрос для семьи.
    """
    request = FamilyRequest.objects.create(
        family=family_card,
        total_amount=1000.00,
        current_amount=500.00,
        header='Нужна помощь',
    )
    return request


@pytest.fixture
def application_volunteer_data_without_avatar():
    """
    Предоставляет словарь с валидными данными для создания заявки волонтера.
    Без аватара.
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
        'accept_confidential_policy': True,
    }


@pytest.fixture
def small_temp_image():
    """
    Создаёт временный файл маленькой картинки для тестов.
    Размер используется в тесте test_images.py.
    """
    with tempfile.NamedTemporaryFile(suffix='.png') as temp_file:
        img = Image.new('RGB', (SMALL_IMAGE_WIDTH, SMALL_IMAGE_HEIGHT), color='blue')
        img.save(temp_file, format='PNG')
        temp_file.seek(0)
        yield temp_file
