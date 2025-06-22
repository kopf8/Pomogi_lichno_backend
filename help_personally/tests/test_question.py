import pytest


@pytest.mark.django_db
def test_create_question(client, url_question_list, question_data):
    """
    Тестирует успешное создание вопроса через POST-запрос.
    Ожидаемый статус ответа: 201 Created.
    """
    response = client.post(url_question_list, question_data)
    assert response.status_code == 201, (
        f'POST-запрос должен вернуть 201 CREATED, {response.status_code}'
    )


@pytest.mark.django_db
def test_missing_field_question(client, url_question_list, empty_field_data):
    """
    Проверяет обработку запроса с отсутствующими обязательными полями.
    Ожидаемый статус ответа: 400 Bad Request.
    """
    response = client.post(url_question_list, empty_field_data)
    assert response.status_code == 400, (
        f'Ожидаем 400 BadRequest, Вы получаете {response.status_code}'
    )


@pytest.mark.django_db
def test_get_method_not_allowed(client, url_question_list):
    """
    Проверяет, что GET-запрос к эндпоинту запрещен.
    Ожидаемый статус ответа: 405 Method Not Allowed.
    """
    response = client.get(url_question_list)
    assert response.status_code == 405, (
        f' Ожидается ответ 405 Method Not Allowed,Вы получаете {response.status_code}'
    )


@pytest.mark.django_db
def test_serialization_fields(client, url_question_list, question_data):
    """
    Проверяет наличие всех ожидаемых полей в ответе после успешного создания вопроса.
    """
    response = client.post(url_question_list, question_data)

    data = response.json()
    for field in [
        'first_name',
        'last_name',
        'middle_name',
        'phone',
        'email',
        'city',
        'question',
        'accept_confidential_policy',
    ]:
        assert field in data


@pytest.mark.django_db
def test_str_method_of_question(str_question):
    """
    Проверяет корректность реализации метода __str__ модели Question.
    Строковое представление должно содержать имя, фамилию и первые 50 символов вопроса.
    """
    expected_str = (
        f'{str_question.first_name} '
        f'{str_question.last_name}: {str_question.question[:50]}'
    )
    assert str(str_question) == expected_str
