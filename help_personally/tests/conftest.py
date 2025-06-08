from io import BytesIO
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
import pytest
from PIL import Image

from backend.models import (
    Document,
    Contacts,
    Requisites,
    Gallery,
    GalleryImage,
    QuestionBlock,
)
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
    return 'api/v1/'


@pytest.fixture
def admin_page():
    return 'admin:index'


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
def create_contact():
    """Фабрика для создания объектов контактов."""

    def _create_contact(contact_type, **kwargs):
        return Contacts.objects.create(contact_type=contact_type, **kwargs)

    return _create_contact


@pytest.fixture
def contact_url():
    """Фабрика для создания url для обращения к ручкам контактов."""

    def _url(contact_id):
        return reverse('api:contacts-detail', args=(contact_id,))

    return _url


@pytest.fixture
def contacts_list_url():
    return reverse('api:contacts-list')


# TODO наполнить БД тестовыми данными. Пока рано.
@pytest.fixture
def gallery():
    gallery = Gallery.objects.create(
        title='Заголовок',
        description='Текст',
    )
    return gallery


@pytest.fixture
def test_image(name='test.jpg', size=(250, 250)):
    img = Image.new('RGB', size)
    content = img.tobytes()
    return SimpleUploadedFile(name, content=content, content_type='image/jpeg')


@pytest.fixture
def galleryimage(gallery, test_image):
    galleryimage = GalleryImage.objects.create(
        gallery=gallery,
        image_file=test_image,
    )
    return galleryimage


@pytest.fixture
def question_block():
    return QuestionBlock.objects.create(label='Заголовок', content='Контент')


@pytest.fixture
def question_block_list_url():
    return reverse('api:question_block-list')


@pytest.fixture
def question_block_retrieve_url(question_block):
    return reverse('api:question_block-detail', args=(question_block.id,))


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
    return reverse('api:document-list')


@pytest.fixture
def document_retrieve_url(document):
    return reverse('api:document-detail', args=(document.id,))
