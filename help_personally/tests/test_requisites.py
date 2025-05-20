import pytest

from backend.models import Requisites


REQUISITES_FIELDS = {
    'name': str,
    'inn': str,
    'kpp': str,
    'ogrn': str,
    'current_account': str,
    'bik': str,
    'executive_director': str,
    'email': str,
    'correspondent_account': str,
    'address': str,
}


@pytest.mark.django_db
def test_retrieve_requisites_status(client, requisites_retrieve_url):
    response = client.get(requisites_retrieve_url)
    assert response.status_code == 200


@pytest.mark.django_db
def test_retrieve_requisites_structure(client, requisites_retrieve_url):
    response = client.get(requisites_retrieve_url)
    data = response.json()
    assert set(data.keys()) == set(REQUISITES_FIELDS.keys())

    for field, expected_type in REQUISITES_FIELDS.items():
        assert isinstance(data[field], expected_type)


@pytest.mark.django_db
def test_retrieve_nonexistent_requisite(client):
    response = client.get('/api/v1/requisites/0/')  # Non-existent ID
    assert response.status_code == 404


@pytest.mark.django_db
def test_list_requisites_status(client, requisites_list_url):
    response = client.get(requisites_list_url)
    assert response.status_code == 200


@pytest.mark.django_db
def test_list_requisites_count(client, requisites_list_url):
    db_count = Requisites.objects.count()
    response = client.get(requisites_list_url)
    assert len(response.json()) == db_count
