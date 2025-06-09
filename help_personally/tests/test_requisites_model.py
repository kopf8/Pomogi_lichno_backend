import pytest
from django.db.utils import IntegrityError
from django.core.exceptions import ValidationError

from backend.models import Requisites
from .fixtures.requisites_fixtures import (
    CRITICAL_REQUISITES_FIELDS,
    VALID_REQUISITES_DATA,
)


@pytest.mark.django_db
@pytest.mark.parametrize('field, max_length', CRITICAL_REQUISITES_FIELDS.items())
def test_inn_max_length_db(field, max_length):
    """Проверяет длину наиболее важных полей реквизитов."""

    invalid_data = {**VALID_REQUISITES_DATA, field: '1' * (max_length + 1)}

    with pytest.raises(ValidationError) as exception:
        req = Requisites.objects.create(**invalid_data)
        req.full_clean()  # call full_clean to start validation

    assert field in str(exception.value), (
        f'Проверка максимальной длины {max_length} для поля {field} не сработала'
    )


@pytest.mark.django_db
def test_inn_unique():
    """Проверяет, что невозможно создать реквизиты с одинаковыми ИНН."""

    Requisites.objects.create(name='Company A', inn='1234567890')

    with pytest.raises(IntegrityError):
        Requisites.objects.create(name='Company B', inn='1234567890')
