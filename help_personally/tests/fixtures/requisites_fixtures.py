from django.urls import reverse
import pytest

from backend.models import Requisites
from backend.constants import RequisitesConst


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

CRITICAL_REQUISITES_FIELDS = {
    'inn': RequisitesConst.INN_MAX_LENGTH,
    'kpp': RequisitesConst.KPP_BIK_MAX_LENGTH,
    'bik': RequisitesConst.KPP_BIK_MAX_LENGTH,
    'current_account': RequisitesConst.ACCOUNT_MAX_LENGTH,
    'correspondent_account': RequisitesConst.ACCOUNT_MAX_LENGTH,
}


@pytest.fixture
def requisite_id():
    return (Requisites.objects.get(id=1).id,)


@pytest.fixture
def requisites_list_url():
    return reverse('api:org_requisites-list')


@pytest.fixture
def requisites_retrieve_url(requisite_id):
    return reverse('api:org_requisites-detail', args=requisite_id)
