import os
import pytest

from backend.models import Document


DOCUMENT_FIELDS = {
    'name': str,
    'original_image': str,
    'thumbnail': str,
}


@pytest.mark.django_db
def test_retrieve_document_status(client, document_retrieve_url):
    """Проверяет, что получение существующего документа возвращает статус 200."""
    response = client.get(document_retrieve_url)
    assert response.status_code == 200, (
        'GET-запрос должен возвращать статус 200 (OK) для существующих документов'
    )


@pytest.mark.django_db
def test_document_response_structure(client, document_retrieve_url):
    """Проверяет, что ответ содержит все ожидаемые поля документа."""
    response = client.get(document_retrieve_url)
    data = response.json()

    assert set(data.keys()) == set(DOCUMENT_FIELDS.keys()), (
        'Структура ответа должна содержать все ожидаемые поля документа'
    )


@pytest.mark.django_db
@pytest.mark.parametrize(
    'field, expected_type',
    DOCUMENT_FIELDS.items(),
)
def test_document_field_types(
    client, document_retrieve_url, field: str, expected_type: type
):
    """Проверяет, что каждое поле документа имеет правильный тип."""
    response = client.get(document_retrieve_url)
    data = response.json()

    assert isinstance(data[field], expected_type), (
        f'Поле {field} должно быть типа {expected_type.__name__}, '
        f'но получено {type(data[field]).__name__}'
    )


@pytest.mark.django_db
def test_retrieve_nonexistent_document(client):
    """Проверяет, что получение несуществующего документа возвращает 404 ошибку."""
    response = client.get('/api/v1/documents/0/')  # Несуществующий ID
    assert response.status_code == 404, (
        'Запрос несуществующих документов должен возвращать статус 404 (Not Found)'
    )


@pytest.mark.django_db
def test_list_document_status(client, document_list_url):
    """Проверяет, что получение списка документов возвращает статус 200."""
    response = client.get(document_list_url)
    assert response.status_code == 200, (
        'GET-запрос списка документов должен возвращать статус 200 (OK)'
    )


@pytest.mark.django_db
def test_list_document_count(client, document_list_url):
    """Проверяет, что количество документов в ответе совпадает с
    количеством документов в базе данных.
    """
    db_count = Document.objects.count()
    response = client.get(document_list_url)
    assert len(response.json()) == db_count, (
        'Количество документов в ответе должно совпадать с количеством в базе данных'
    )


@pytest.mark.django_db
def test_document_creation_uploads_file(document):
    """Проверяет, что при создании документа создается файл
    оригинального изображения."""
    assert os.path.exists(document.original_image.path)
    assert 'test_image' in document.original_image.name


@pytest.mark.django_db
def test_thumbnail_created(document):
    """Проверяет, что при создании документа создается файл для предпросмотра."""
    assert document.thumbnail
    assert os.path.exists(document.thumbnail.path)
    assert 'thumbnail' in document.thumbnail.name


@pytest.mark.django_db
def test_file_cleanup_on_delete(document):
    """Проверяет, что при удалении документа удаляются и соответствующие файлы."""
    original_path = document.original_image.path
    thumbnail_path = document.thumbnail.path

    assert os.path.exists(original_path)
    assert os.path.exists(thumbnail_path)

    document.delete()

    assert not os.path.exists(original_path)
    assert not os.path.exists(thumbnail_path)
