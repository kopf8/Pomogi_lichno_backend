import pytest
from PIL import Image
from django.core.files.uploadedfile import SimpleUploadedFile

from backend.models import Gallery, GalleryImage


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
