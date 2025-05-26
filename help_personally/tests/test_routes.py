from http import HTTPStatus

import pytest
from django.urls import reverse
from pytest_django.asserts import assertRedirects


@pytest.mark.parametrize(
    'name',
    (
        'index_page',
        'api_page',
    ),
)
def test_index_page_for_anonymous(client, name):
    """Начальная страница сайта существует."""
    response = client.get(name)
    assert response.status_code == HTTPStatus.NOT_FOUND


@pytest.mark.parametrize(
    'name',
    (
        'schema-swagger-ui',
        'schema-redoc',
    ),
)
def test_pages_availability_for_anonymous(client, name):
    """Страницы swagger и redoc в существуют."""
    url = reverse(name)
    response = client.get(f'{url}')
    assert response.status_code == HTTPStatus.OK


def test_pages_availability_for_admin(admin_client, admin_pages_name_list):
    """В админке начальная и страницы моделей доступны для админа."""
    for name in admin_pages_name_list:
        url = reverse(name)
        response = admin_client.get(url)
        assert response.status_code == HTTPStatus.OK


def test_redirects(client, admin_pages_name_list):
    """В админке начальная и страницы моделей доступны для админа, редирект."""
    for name in admin_pages_name_list:
        login_url = reverse('admin:login')
        url = reverse(name)
        response = client.get(url)
        expected_url = f'{login_url}?next={url}'
        assertRedirects(response, expected_url)
