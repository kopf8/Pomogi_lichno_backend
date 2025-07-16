import pytest
from rest_framework import status
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_post_data_on_endpoint_donation_and_create(
    create_family,
    create_family_request,
    family_url,
    donation_endpoint_data,
):
    """Функция тестирует успешный вэбхук с записю в БД.
    family_id=1, в БД уже существует.
    """
    family = create_family(
        family_name='Ивановы',
    )
    create_family_request(family=family, total_amount=1000)
    client = APIClient()
    response = client.post(family_url, data=donation_endpoint_data, format='json')
    assert response.status_code == status.HTTP_200_OK, (
        'POST-запрос должен возвращать статус 200 (OK) для существующих'
        ' записей контактной информации'
    )
    headers = response.headers
    assert headers['Allow'] == 'POST, OPTIONS' and headers['Content-Length'] == '0'


@pytest.mark.django_db
def test_post_data_on_endpoint_donation_and_create_with_empty_family_id(
    create_family,
    create_family_request,
    family_url,
    donation_endpoint_empty_family_id_data,
):
    """Функция тестирует успешный вэбхук с записю в БД.
    где family_id=''.
    """
    family = create_family(
        family_name='Ивановы',
    )
    create_family_request(family=family, total_amount=1000)
    client = APIClient()
    response = client.post(
        family_url, data=donation_endpoint_empty_family_id_data, format='json'
    )
    assert response.status_code == status.HTTP_200_OK, (
        'POST-запрос должен возвращать статус 200 (OK) для существующих'
        ' записей контактной информации'
    )
    headers = response.headers
    assert headers['Allow'] == 'POST, OPTIONS' and headers['Content-Length'] == '0'


@pytest.mark.django_db
def test_post_data_on_endpoint_donation_and_create_with_empty_first_name(
    create_family,
    create_family_request,
    family_url,
    donation_endpoint_empty_first_name_data,
):
    """Функция тестирует успешный вэбхук с записю в БД.
    где family_id=''.
    """
    family = create_family(
        family_name='Ивановы',
    )
    create_family_request(family=family, total_amount=1000)
    client = APIClient()
    response = client.post(
        family_url, data=donation_endpoint_empty_first_name_data, format='json'
    )
    assert response.status_code == status.HTTP_200_OK, (
        'POST-запрос должен возвращать статус 200 (OK) для существующих'
        ' записей контактной информации'
    )
    headers = response.headers
    assert headers['Allow'] == 'POST, OPTIONS' and headers['Content-Length'] == '0'


@pytest.mark.django_db
def test_post_data_on_endpoint_donation_and_create_with_empty_metadata(
    create_family,
    create_family_request,
    family_url,
    donation_endpoint_empty_metadata_data,
):
    """Функция тестирует успешный вэбхук с записю в БД.
    family_id отсутствует metadata = {}.
    """
    family = create_family(
        family_name='Ивановы',
    )
    create_family_request(family=family, total_amount=1000)
    client = APIClient()
    response = client.post(
        family_url, data=donation_endpoint_empty_metadata_data, format='json'
    )
    assert response.status_code == status.HTTP_200_OK, (
        'POST-запрос должен возвращать статус 200 (OK) для существующих'
        ' записей контактной информации'
    )
    headers = response.headers
    assert headers['Allow'] == 'POST, OPTIONS' and headers['Content-Length'] == '0'


@pytest.mark.django_db
def test_post_data_on_endpoint_donation_and_create_with_fake_metadata(
    create_family,
    create_family_request,
    family_url,
    donation_endpoint_fake_metadata_data,
):
    """Функция тестирует успешный вэбхук с записю в БД.
    family_id отсутствует metadata = {'fake': 'fake'}.
    """
    family = create_family(
        family_name='Ивановы',
    )
    create_family_request(family=family, total_amount=1000)
    client = APIClient()
    response = client.post(
        family_url, data=donation_endpoint_fake_metadata_data, format='json'
    )
    assert response.status_code == status.HTTP_200_OK, (
        'POST-запрос должен возвращать статус 200 (OK) для существующих'
        ' записей контактной информации'
    )
    headers = response.headers
    assert headers['Allow'] == 'POST, OPTIONS' and headers['Content-Length'] == '0'


@pytest.mark.django_db
def test_get_data_on_endpoint_donation_and_create(
    create_family,
    family_url,
    donation_endpoint_data,
):
    """Функция тестирует endpoint вэбхук на неподдерживаемый метод."""
    client = APIClient()
    response = client.get(family_url, data=donation_endpoint_data, format='json')
    assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED, (
        'GET-запрос должен возвращать статус 405 (METHOD_NOT_ALLOWED) для существующих'
        ' записей контактной информации'
    )


@pytest.mark.django_db
def test_post_data_on_endpoint_donation_and_create_with_wrong_family_id(
    create_family,
    family_url,
    donation_endpoint_data_with_wrong_family_id,
):
    """Функция тестирует неуспешный вэбхук с записю в БД.
    Предоставлен корректный json, но family_id не существут в БД.
    """
    client = APIClient()
    response = client.post(
        family_url, data=donation_endpoint_data_with_wrong_family_id, format='json'
    )
    assert response.status_code == status.HTTP_400_BAD_REQUEST, (
        'POST-запрос должен возвращать статус 400 (BAD_REQUEST) для существующих'
        ' записей '
    )
    assert 'Недопустимый первичный ключ' in str(response.json())
