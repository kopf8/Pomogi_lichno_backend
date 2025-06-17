from django.urls import reverse
import pytest

from backend.models import Contacts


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
