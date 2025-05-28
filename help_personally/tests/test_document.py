import os
import pytest

from backend.models import Document


DOCUMENT_FIELDS = {
    'name': str,
    'original_image': str,  # URL данного файла
    'thumbnail': str,  # URL данного файла
}


@pytest.mark.django_db
def test_retrieve_document_status(client, document_retrieve_url):
    response = client.get(document_retrieve_url)
    assert response.status_code == 200, (
        'GET-запрос должен возвращать статус 200 (OK) для существующих документов'
    )


@pytest.mark.django_db
def test_retrieve_document_structure(client, document_retrieve_url):
    response = client.get(document_retrieve_url)
    data = response.json()
    assert set(data.keys()) == set(DOCUMENT_FIELDS.keys()), (
        'Структура ответа должна содержать все ожидаемые поля документов'
    )

    for field, expected_type in DOCUMENT_FIELDS.items():
        assert isinstance(data[field], expected_type), (
            f'Поле {field} должно быть типа {expected_type.__name__}, '
            f'получено {type(data[field]).__name__}'
        )


@pytest.mark.django_db
def test_retrieve_nonexistent_document(client):
    response = client.get('/api/v1/documents/0/')  # Несуществующий ID
    assert response.status_code == 404, (
        'Запрос несуществующих документов должен возвращать статус 404 (Not Found)'
    )


@pytest.mark.django_db
def test_list_document_status(client, document_list_url):
    response = client.get(document_list_url)
    assert response.status_code == 200, (
        'GET-запрос списка документов должен возвращать статус 200 (OK)'
    )


@pytest.mark.django_db
def test_list_document_count(client, document_list_url):
    db_count = Document.objects.count()
    response = client.get(document_list_url)
    assert len(response.json()) == db_count, (
        'Количество документов в ответе должно совпадать с количеством в базе данных'
    )


@pytest.mark.django_db
def test_document_creation_uploads_file(document):
    assert os.path.exists(document.original_image.path)
    assert 'test_image' in document.original_image.name


@pytest.mark.django_db
def test_thumbnail_created(document):
    assert document.thumbnail
    assert os.path.exists(document.thumbnail.path)
    assert 'thumbnail' in document.thumbnail.name


@pytest.mark.django_db
def test_file_cleanup_on_delete(document):
    original_path = document.original_image.path
    thumbnail_path = document.thumbnail.path

    assert os.path.exists(original_path)
    assert os.path.exists(thumbnail_path)

    document.delete()

    assert not os.path.exists(original_path)
    assert not os.path.exists(thumbnail_path)
