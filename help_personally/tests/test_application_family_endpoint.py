import pytest
from backend.models import FamilyApplication


def get_model_fields():
    """Вспомогательная функция, которая возвращает поля модели."""
    model_fields = []
    a_model_fields = FamilyApplication._meta.get_fields()
    for field in a_model_fields:
        if field.name != 'id':
            model_fields.append(field.name)
    return model_fields


def pytest_generate_tests(metafunc):
    """Хук для генерации параметров."""
    if 'model_field' in metafunc.fixturenames:
        params = metafunc.module.get_model_fields()
        metafunc.parametrize('model_field', params)


@pytest.mark.django_db
def test_create_application_family_with_confident_policy_false(
    client,
    url_application_family_list,
    application_family_data_with_false_confident_policy,
):
    """
    Тестирует неуспешное создание вопроса через POST-запрос,
    если не принята политика конфиденциальности.
    Ожидаемый статус ответа: 400 Bad Request.
    """
    response = client.post(
        url_application_family_list, application_family_data_with_false_confident_policy
    )
    assert response.status_code == 400, (
        f'POST-запрос должен вернуть 400 Bad Request, {response.status_code}'
    )


@pytest.mark.django_db
def test_create_application_family_with_wrong_format_phone_number(
    client,
    url_application_family_list,
    application_family_data_with_wrong_format_phone_number,
):
    """
    Тестирует неуспешное создание заявки волонтера через POST-запрос,
    если не принята политика конфиденциальности.
    Ожидаемый статус ответа: 400 Bad Request.
    """
    response = client.post(
        url_application_family_list,
        application_family_data_with_wrong_format_phone_number,
    )
    assert response.status_code == 400, (
        f'POST-запрос должен вернуть 400 Bad Request, {response.status_code}'
    )


@pytest.mark.django_db
def test_missing_field_application_family(
    client, url_application_family_list, application_family_data, model_field
):
    """
    Проверяет обработку запроса с отсутствующими обязательными полями.
    Ожидаемый статус ответа: 400 Bad Request.
    """
    if model_field in application_family_data and model_field not in [
        'id',
        'middle_name',
        'district',
        'status',
    ]:
        del application_family_data[model_field]
        response = client.post(url_application_family_list, application_family_data)
        assert response.status_code == 400, (
            f'Ожидаем 400 BadRequest, Вы получаете {response.status_code} '
            f'при отсутствии поля {model_field}, проверьте это поле required?'
        )


@pytest.mark.django_db
def test_create_application_family(
    client, url_application_family_list, application_family_data
):
    """
    Тестирует успешное создание вопроса через POST-запрос.
    Ожидаемый статус ответа: 201 Created.
    """
    response = client.post(url_application_family_list, application_family_data)
    assert response.status_code == 201, (
        f'POST-запрос должен вернуть 201 CREATED, {response.status_code}'
    )


@pytest.mark.django_db
def test_create_application_family_with_the_same_phone(
    client, url_application_family_list, application_family_data
):
    """
    Тестирует неуспешное создание вопроса через POST-запрос.
    Ожидаемый статус ответа: 400 Bad Request.
    """
    response = client.post(url_application_family_list, application_family_data)
    response = client.post(url_application_family_list, application_family_data)
    assert response.status_code == 400, (
        f'POST-запрос должен вернуть 400 Bad Request, {response.status_code}'
    )


@pytest.mark.django_db
def test_create_application_family_with_the_same_email(
    client, url_application_family_list, application_family_data
):
    """
    Тестирует неуспешное создание вопроса через POST-запрос.
    Ожидаемый статус ответа: 400 Bad Request.
    """
    response = client.post(url_application_family_list, application_family_data)
    application_family_data['phone'] = '+79113422335'
    response = client.post(url_application_family_list, application_family_data)
    assert response.status_code == 400, (
        f'POST-запрос должен вернуть 400 Bad Request, {response.status_code}'
    )


@pytest.mark.django_db
def test_create_application_family_with_the_different_email_and_phone(
    client, url_application_family_list, application_family_data
):
    """
    Тестирует успешное создание вопроса через POST-запрос c разными телефоном и email.
    Ожидаемый статус ответа: 201 Created.
    """
    response = client.post(url_application_family_list, application_family_data)
    application_family_data['phone'] = '+79113422335'
    application_family_data['email'] = 'user@nowhere.org'
    response = client.post(url_application_family_list, application_family_data)
    assert response.status_code == 201, (
        f'POST-запрос должен вернуть 201 CREATED, {response.status_code}'
    )


@pytest.mark.django_db
def test_get_method_not_allowed(client, url_application_family_list):
    """
    Проверяет, что GET-запрос к эндпоинту запрещен.
    Ожидаемый статус ответа: 405 Method Not Allowed.
    """
    response = client.get(url_application_family_list)
    assert response.status_code == 405, (
        f' Ожидается ответ 405 Method Not Allowed,Вы получаете {response.status_code}'
    )


@pytest.mark.django_db
def test_serialization_fields(
    client, url_application_family_list, application_family_data
):
    """
    Проверяет наличие всех ожидаемых полей в ответе после успешного создания запроса.
    В данном случае только headers содержащие строки:
    allow: POST,OPTIONS
    content-length: 0
    """
    response = client.post(url_application_family_list, application_family_data)

    data = response.headers
    assert data['Allow'] == 'POST, OPTIONS' and data['Content-Length'] == '0'
