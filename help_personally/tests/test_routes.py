from http import HTTPStatus
from django.apps import apps

import pytest
from django.urls import reverse
from pytest_django.asserts import assertRedirects


def backend_models_names():
    """вспомогательная функция, которая возвращает параметры (модели)"""
    backend_app = apps.get_app_config('backend')
    return [
        f'admin:backend_{model.__name__.lower()}_changelist'
        for model in backend_app.get_models()
        if model.__name__ not in ('CustomUser',)
    ]


def pytest_generate_tests(metafunc):
    """Хук для генерации параметров"""
    if 'admin_pages_name' in metafunc.fixturenames:
        params = metafunc.module.backend_models_names()
        metafunc.parametrize('admin_pages_name', params)


@pytest.mark.parametrize(
    'name',
    (
        'index_page',
        'api_page',
    ),
)
def test_index_page_for_anonymous(client, name):
    response = client.get(name)
    assert response.status_code == HTTPStatus.NOT_FOUND, (
        f'index | api возвращает {HTTPStatus.NOT_FOUND} - это не сайт а бэкенд.'
    )


@pytest.mark.parametrize(
    'name',
    (
        'schema-swagger-ui',
        'schema-redoc',
    ),
)
def test_pages_availability_for_anonymous(client, name):
    url = reverse(name)
    response = client.get(f'{url}')
    assert response.status_code == HTTPStatus.OK, (
        f'Страницы swagger и redoc в существуют, должны возвращать {HTTPStatus.OK}'
    )


def test_pages_availability_for_admin(admin_client, admin_pages_name):
    url = reverse(admin_pages_name)
    response = admin_client.get(url)
    assert response.status_code == HTTPStatus.OK, (
        'В админке начальная и страницы моделей доступны для админа.'
    )


def test_redirects(client, admin_pages_name):
    login_url = reverse('admin:login')
    url = reverse(admin_pages_name)
    response = client.get(url)
    expected_url = f'{login_url}?next={url}'
    (
        assertRedirects(response, expected_url),
        ('В админке начальная и страницы моделей доступны для админа, редирект.'),
    )
