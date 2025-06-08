import pytest

from backend.models import QuestionBlock


QUESTION_BLOCK_FIELDS = {
    'label': str,
    'content': str,
}


@pytest.mark.django_db
def test_retrieve_question_block_status(client, question_block_retrieve_url):
    response = client.get(question_block_retrieve_url)
    assert response.status_code == 200, (
        'GET-запрос должен возвращать статус 200 (OK) для существующего блока вопросов'
    )


@pytest.mark.django_db
def test_retrieve_question_block_structure(client, question_block_retrieve_url):
    response = client.get(question_block_retrieve_url)
    data = response.json()
    assert set(data.keys()) == set(QUESTION_BLOCK_FIELDS.keys()), (
        'Структура ответа должна содержать все ожидаемые поля блока вопросов'
    )

    for field, expected_type in QUESTION_BLOCK_FIELDS.items():
        assert isinstance(data[field], expected_type), (
            f'Поле {field} должно быть типа {expected_type.__name__}, '
            f'получено {type(data[field]).__name__}'
        )


@pytest.mark.django_db
def test_retrieve_nonexistent_question_block(client):
    response = client.get('/api/v1/question_block/0/')  # Несуществующий ID
    assert response.status_code == 404, (
        'Запрос несуществующих блоков вопросов должен возвращать статус 404 (Not Found)'
    )


@pytest.mark.django_db
def test_list_question_block_status(client, question_block_list_url):
    response = client.get(question_block_list_url)
    assert response.status_code == 200, (
        'GET-запрос списка блоков вопросов должен возвращать статус 200 (OK)'
    )


@pytest.mark.django_db
def test_list_question_block_count(client, question_block_list_url):
    db_count = QuestionBlock.objects.count()
    response = client.get(question_block_list_url)
    assert len(response.json()) == db_count, (
        'Количество блоков вопросов в ответе должно совпадать'
        ' с количеством в базе данных'
    )
