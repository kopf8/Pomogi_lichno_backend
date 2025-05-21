from django.urls import reverse
import pytest

from backend.models import Requisites, Contacts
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
def create_contact():
    """Фабрика для создания объектов контактов."""

    def _create_contact(contact_type, **kwargs):
        return Contacts.objects.create(contact_type=contact_type, **kwargs)

    return _create_contact


@pytest.fixture
def contact_url():
    """Фабрика для создания url для обращения к ручкам контактов."""

    def _url(contact_id):
        return reverse('api:contacts-detail', args=(contact_id,))

    return _url


@pytest.fixture
def contacts_list_url():
    return reverse('api:contacts-list')
