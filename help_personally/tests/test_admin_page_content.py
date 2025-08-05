from django.urls import reverse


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
    if model_name.__name__ == 'MDContent':
        return
    url = reverse(f'admin:backend_{model_name.__name__.lower()}_changelist')
    response_text = admin_client.get(
        url,
    ).text
    assert (
        f'<a href="/admin/backend/{model_name.__name__.lower()}/add/" class="addlink">'
    ) in response_text, f'На странице модели {model_name} должна быть кнопка добавить'


def test_model_add_page(admin_client, model_name):
    if model_name.__name__ == 'MDContent':
        return
    url = reverse(f'admin:backend_{model_name.__name__.lower()}_add')
    response_text = admin_client.get(
        url,
    ).text
    assert (
        f'method="post" id="{model_name.__name__.lower()}_form" novalidate>'
    ) in response_text, f'На странице модели {model_name} должна быть форма ввода'


def test_model_verbose_name(
    model_name,
):
    name = model_name._meta.model_name.replace(' ', '')
    verbose_name = model_name._meta.verbose_name.replace(' ', '')
    assert verbose_name != name, 'Проверьте наличие в модели verbose_name'


def test_model_plural_name(
    model_name,
):
    if model_name._meta.model_name not in ['requisites', 'mdcontent', 'blog',
                                           'helpedoffline', 'helpedonline', 
                                           'aboutimage']:
        verbose_name = model_name._meta.verbose_name.replace(' ', '')
        plural_name = model_name._meta.verbose_name_plural.replace(' ', '')
        assert plural_name != verbose_name, (
            'Проверьте наличие в модели verbose_name_plural'
        )
