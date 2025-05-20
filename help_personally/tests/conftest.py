from django.urls import reverse
import pytest

from backend.models import Requisites


@pytest.fixture
def requisite_id():
    return (Requisites.objects.get(id=1).id,)


@pytest.fixture
def requisites_url():
    return reverse('api:requisites-list')


@pytest.fixture
def requisite_item_url(requisite_id):
    return reverse('api:requisites-detail', args=requisite_id)
