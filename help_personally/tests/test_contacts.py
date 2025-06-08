import pytest

from backend.models import Contacts


NON_LINK_CONTACTS_FIELDS = {
    'contact_type': str,
    'title': str,
    'details': list,
}

LINK_CONTACTS_FIELDS = {
    **NON_LINK_CONTACTS_FIELDS.copy(),
    'url': str,
}
# Количество создаваемых Контактов в дата-миграции. Удалить после выноса данных для
# дата-миграций в json file
CONTACTS_DATA_MIGRATION_OBJECT_COUNT = 3


@pytest.mark.django_db
def test_data_migration_was_applied():
    db_count = Contacts.objects.count()

    assert db_count == CONTACTS_DATA_MIGRATION_OBJECT_COUNT, (
        'Проверьте, что дата-миграции были применены'
    )


@pytest.mark.django_db
def test_retrieve_contacts_status(client, create_contact, contact_url):
    contact = create_contact(
        contact_type='phone', details=['81231234567'], title='Телефон'
    )

    url = contact_url(contact.id)
    response = client.get(url)
    assert response.status_code == 200, (
        'GET-запрос должен возвращать статус 200 (OK) для существующих'
        ' записей контактной информации'
    )


@pytest.mark.parametrize(
    'contact_type, contact_arguments, expected_fields',
    [
        (
            'phone',
            {'details': ['81231234567'], 'title': 'Телефон'},
            NON_LINK_CONTACTS_FIELDS,
        ),
        (
            'link',
            {
                'details': ['Мой классный адрес'],
                'title': 'Адрес',
                'url': 'https://github.com/OksShubina/Pomogi_lichno_backend/pull/92',
            },
            LINK_CONTACTS_FIELDS,
        ),
    ],
)
@pytest.mark.django_db
def test_retrieve_contacts_structure(
    client,
    create_contact,
    contact_url,
    contact_type,
    contact_arguments,
    expected_fields,
):
    contact = create_contact(contact_type=contact_type, **contact_arguments)

    url = contact_url(contact.id)

    response = client.get(url)
    data = response.json()

    assert set(data.keys()) == set(expected_fields.keys()), (
        'Структура ответа должна содержать все ожидаемые поля записей '
        'контактной информации'
    )

    for field, expected_type in expected_fields.items():
        assert isinstance(data[field], expected_type), (
            f'Поле {field} должно быть типа {expected_type.__name__}, '
            f'получено {type(data[field]).__name__}'
        )


@pytest.mark.django_db
def test_retrieve_nonexistent_contact(client):
    response = client.get('/api/v1/contacts/0/')  # Несуществующий ID
    assert response.status_code == 404, (
        'Запрос несуществующих записей контактной информации должен возвращать'
        ' статус 404 (Not Found)'
    )


@pytest.mark.django_db
def test_list_contacts_status(client, contacts_list_url):
    response = client.get(contacts_list_url)
    assert response.status_code == 200, (
        'GET-запрос списка записей контактной информации должен возвращать'
        ' статус 200 (OK)'
    )


@pytest.mark.django_db
def test_list_contacts_count(client, contacts_list_url):
    db_count = Contacts.objects.count()
    response = client.get(contacts_list_url)
    assert len(response.json()) == db_count, (
        'Количество записей контактной информации в ответе должно совпадать'
        ' с количеством в базе данных'
    )
