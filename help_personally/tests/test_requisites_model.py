import pytest
from django.db.utils import IntegrityError
from django.core.exceptions import ValidationError

from backend.models import Requisites
from backend.constants import ACCOUNT_MAX_LENGTH, INN_MAX_LENGTH, KPP_BIK_MAX_LENGTH


CRITICAL_FIELDS = {
    'inn': INN_MAX_LENGTH,
    'kpp': KPP_BIK_MAX_LENGTH,
    'bik': KPP_BIK_MAX_LENGTH,
    'current_account': ACCOUNT_MAX_LENGTH,
    'correspondent_account': ACCOUNT_MAX_LENGTH,
}


@pytest.mark.django_db
@pytest.mark.parametrize('field, max_length', CRITICAL_FIELDS.items())
def test_inn_max_length_db(field, max_length):
    """Проверяет длину наиболее важных полей реквизитов."""

    valid_data = {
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

    invalid_data = {**valid_data, field: '1' * (max_length + 1)}

    with pytest.raises(ValidationError) as exception:
        req = Requisites.objects.create(**invalid_data)
        req.full_clean()  # call full_clean to start validation

    assert field in str(exception.value)


@pytest.mark.django_db
def test_inn_unique():
    """Проверяет, что невозможно создать реквизиты с одинаковыми ИНН."""

    Requisites.objects.create(name='Company A', inn='1234567890')

    with pytest.raises(IntegrityError):
        Requisites.objects.create(name='Company B', inn='1234567890')
