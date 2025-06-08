from django.urls import reverse
import pytest


from django.apps import apps
from django.contrib.admin.sites import site


def backend_models():
    """вспомогательная функция, которая возвращает параметры (модели)"""
    backend_app = apps.get_app_config('backend')
    return [
        model
        for model in backend_app.get_models()
        if model.__name__ not in ('CustomUser',)
    ]


def pytest_generate_tests(metafunc):
    """Хук для генерации параметров"""
    if 'model_name' in metafunc.fixturenames:
        params = metafunc.module.backend_models()
        metafunc.parametrize('model_name', params)


def test_model_is_registered(model_name):
    assert site.is_registered(model_name) is True, (
        f'Модель {model_name} не зарегистрирована в админке.'
    )


def test_link_application_name_on_index_admin_page(admin_client, admin_page):
    url = reverse(admin_page)
    response_text = admin_client.get(
        url,
    ).text
    assert ('<a href="/admin/backend/" class="section"') in response_text, (
        'На "index:admin" должна быть ссылка "/admin/backend/"'
    )


def test_link_models_on_index_admin_page(admin_client, admin_page, model_name):
    url = reverse(admin_page)
    response_text = admin_client.get(
        url,
    ).text
    assert (
        f'<a href="/admin/backend/{model_name.__name__.lower()}/">'
    ) in response_text, (
        f'На "index:admin" должна быть ссылка на страницу модели {model_name}'
    )


def test_model_changelist_page(admin_client, model_name):
    url = reverse(f'admin:backend_{model_name.__name__.lower()}_changelist')
    response_text = admin_client.get(
        url,
    ).text
    assert (
        f'<a href="/admin/backend/{model_name.__name__.lower()}/add/" class="addlink">'
    ) in response_text, f'На странице модели {model_name} должна быть кнопка добавить'


def test_model_add_page(admin_client, model_name):
    url = reverse(f'admin:backend_{model_name.__name__.lower()}_add')
    response_text = admin_client.get(
        url,
    ).text
    assert (
        f'method="post" id="{model_name.__name__.lower()}_form" novalidate>'
    ) in response_text, f'На странице модели {model_name} должна быть форма ввода'


# TODO для тестирования измениния и удаления нужно добавить фикстур объектов
@pytest.mark.parametrize(
    'url_end, start_word',
    (
        ('delete', 'удалить'),
        ('change', 'Изменить'),
    ),
)
def test_galery_model_del_change_page(admin_client, gallery, url_end, start_word):
    url = reverse(f'admin:backend_gallery_{url_end}', args=[gallery.id])
    response_text = admin_client.get(url).text
    assert (f'{start_word} gallery') in response_text, (
        f'На странице модели Gallery есть объект для {url_end}.'
    )


@pytest.mark.parametrize(
    'url_end, start_word',
    (
        ('delete', 'удалить'),
        ('change', 'Изменить'),
    ),
)
def test_galeryimage_model_del_change_page(
    admin_client, galleryimage, url_end, start_word
):
    url = reverse(f'admin:backend_galleryimage_{url_end}', args=[galleryimage.id])
    response_text = admin_client.get(url).text
    assert (f'{start_word} gallery image') in response_text, (
        f'На странице модели Gallery Image есть объект для {url_end}.'
    )
