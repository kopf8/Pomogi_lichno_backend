from io import BytesIO
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
import pytest
from PIL import Image

from backend.models import Document, Requisites, QuestionBlock
from backend.models import __all__ as models
from backend.constants import (
    INN_MAX_LENGTH,
    KPP_BIK_MAX_LENGTH,
    ACCOUNT_MAX_LENGTH,
)


VALID_REQUISITES_DATA = {
    'name': 'Test Company',
    'inn': '123456789012',
    'kpp': '123456789',
    'ogrn': '1234567890123',
    'current_account': '12345678901234567890',
    'bik': '123456789',
    'executive_director': 'John Doe',
    'email': 'test@example.com',
    'correspondent_account': '12345678901234567890',
    'address': '123 Main St',
}

CRITICAL_FIELDS = {
    'inn': INN_MAX_LENGTH,
    'kpp': KPP_BIK_MAX_LENGTH,
    'bik': KPP_BIK_MAX_LENGTH,
    'current_account': ACCOUNT_MAX_LENGTH,
    'correspondent_account': ACCOUNT_MAX_LENGTH,
}


@pytest.fixture
def index_page():
    return '/'


@pytest.fixture
def api_page():
    return 'api/v1'


@pytest.fixture
def admin_page():
    return 'admin:index'


@pytest.fixture
def admin_pages_name_list():
    name_list = ['admin:index']
    for model in models:
        name_list.append(f'admin:backend_{model.lower()}_changelist')
    return name_list


@pytest.fixture
def requisite_id():
    return (Requisites.objects.get(id=1).id,)


@pytest.fixture
def requisites_list_url():
    return reverse('api:requisites-list')


@pytest.fixture
def requisites_retrieve_url(requisite_id):
    return reverse('api:requisites-detail', args=requisite_id)


@pytest.fixture
def question_block():
    return QuestionBlock.objects.create(label='Заголовок', content='Контент')


@pytest.fixture
def question_block_list_url():
    return reverse('api:questions-list')


@pytest.fixture
def question_block_retrieve_url(question_block):
    return reverse('api:questions-detail', args=(question_block.id,))


@pytest.fixture
def document(request):
    image = Image.new('RGB', (1, 1), color='red')
    image_file = BytesIO()
    image.save(image_file, 'JPEG')
    image_file.seek(0)
    test_image = SimpleUploadedFile('test_image.jpg', image_file.read(), 'image/jpeg')

    document = Document.objects.create(
        name='Тестовое изображение', original_image=test_image
    )
    yield document
    if Document.objects.filter(id=document.id).exists():
        document.delete()


@pytest.fixture
def document_list_url():
    return reverse('api:documents-list')


@pytest.fixture
def document_retrieve_url(document):
    return reverse('api:documents-detail', args=(document.id,))
