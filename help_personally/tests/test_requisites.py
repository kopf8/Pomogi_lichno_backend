import pytest


REQUISITES_FIELDS = {
    'name',
    'inn',
    'kpp',
    'ogrn',
    'current_account',
    'bik',
    'executive_director',
    'email',
    'correspondent_account',
    'address',
}


@pytest.mark.django_db
def test_retrieve_requisites_status(client, requisite_item_url):
    response = client.get(requisite_item_url)
    assert response.status_code == 200


@pytest.mark.django_db
def test_retrieve_requisites_structure(client, requisite_item_url):
    response = client.get(requisite_item_url)
    keys = response.json().keys()
    assert set(keys) == REQUISITES_FIELDS


@pytest.mark.django_db
def test_list_requisites_status(client, requisites_url):
    response = client.get(requisites_url)
    assert response.status_code == 200
