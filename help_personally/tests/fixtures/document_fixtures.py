from io import BytesIO
from django.urls import reverse
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image

from backend.models import Document


@pytest.fixture
def document(request):
    image = Image.new('RGB', (1, 1), color='red')
    image_file = BytesIO()
    image.save(image_file, 'JPEG')
    image_file.seek(0)
    test_image = SimpleUploadedFile('test_image.jpg', image_file.read(), 'image/jpeg')

    document = Document.objects.create(
        name='Тестовое изображение',
        label='inn',
        show_on_docs_page=True,
        original_file=test_image,
    )
    yield document
    if Document.objects.filter(id=document.id).exists():
        document.delete()


@pytest.fixture
def document_list_url():
    return reverse('api:document-list')


@pytest.fixture
def document_retrieve_url(document):
    return reverse('api:document-detail', args=(document.label,))
