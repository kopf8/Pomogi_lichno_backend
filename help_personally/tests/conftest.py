from django.urls import reverse
import pytest

from backend.models import Requisites, QuestionBlock
from backend.constants import (
    INN_MAX_LENGTH,
    KPP_BIK_MAX_LENGTH,
    ACCOUNT_MAX_LENGTH,
)


VALID_REQUISITES_DATA = {
    'name': 'Test Company',
    'inn': '123456789012',
    'kpp': '123456789',
    'ogrn': '1234567890123',
    'current_account': '12345678901234567890',
    'bik': '123456789',
    'executive_director': 'John Doe',
    'email': 'test@example.com',
    'correspondent_account': '12345678901234567890',
    'address': '123 Main St',
}

CRITICAL_FIELDS = {
    'inn': INN_MAX_LENGTH,
    'kpp': KPP_BIK_MAX_LENGTH,
    'bik': KPP_BIK_MAX_LENGTH,
    'current_account': ACCOUNT_MAX_LENGTH,
    'correspondent_account': ACCOUNT_MAX_LENGTH,
}


@pytest.fixture
def requisite_id():
    return (Requisites.objects.get(id=1).id,)


@pytest.fixture
def requisites_list_url():
    return reverse('api:requisites-list')


@pytest.fixture
def requisites_retrieve_url(requisite_id):
    return reverse('api:requisites-detail', args=requisite_id)


@pytest.fixture
def question_block():
    return QuestionBlock.objects.create(label='Заголовок', content='Контент')


@pytest.fixture
def question_block_id(question_block):
    return (question_block.id,)


@pytest.fixture
def question_block_list_url():
    return reverse('api:questions-list')


@pytest.fixture
def question_block_retrieve_url(question_block_id):
    return reverse('api:questions-detail', args=question_block_id)
