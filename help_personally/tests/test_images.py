from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image
import pytest

from backend.models import FamilyImage, RequestImage, VolunteerApplication
from backend.constants import (
    IMAGE_MAX_WIDTH,
    IMAGE_MAX_HEIGHT,
)
from tests.constants import (
    BIG_IMAGE_HEIGHT,
    BIG_IMAGE_WIDTH,
    SMALL_IMAGE_HEIGHT,
    SMALL_IMAGE_WIDTH,
)


@pytest.mark.parametrize(
    'image_fixture, expected_size',
    [
        (
            'big_temp_image',
            (BIG_IMAGE_WIDTH, BIG_IMAGE_HEIGHT),
        ),  # имя фикстуры большой картинки и её изначальный размер
        (
            'small_temp_image',
            (SMALL_IMAGE_WIDTH, SMALL_IMAGE_HEIGHT),
        ),  # имя фикстуры маленькой картинки и её размер
    ],
)
def test_family_image_is_compressed_and_converted(
    family_card, request, image_fixture, expected_size
):
    """
    Проверяет, что изображение конвертируется в jpg и корректно сжимается,
    только если превышает max-размер.
    """
    temp_image = request.getfixturevalue(image_fixture)
    uploaded = SimpleUploadedFile(
        'test.png',
        temp_image.read(),
        content_type='image/png',
    )
    family_image = FamilyImage(family=family_card, image=uploaded, title='Тест')
    family_image.save()
    family_image.refresh_from_db()
    with family_image.image.open('rb') as img_file:
        img = Image.open(img_file)
        assert img.format == 'JPEG'

        # Проверяем уменьшение (если большое) или сохранение размера (если маленькое)
        max_w, max_h = IMAGE_MAX_WIDTH, IMAGE_MAX_HEIGHT
        original_w, original_h = expected_size
        if original_w > max_w or original_h > max_h:
            assert img.width <= max_w
            assert img.height <= max_h
        else:
            assert img.width == original_w
            assert img.height == original_h


def test_request_image_is_compressed_and_converted(family_request, big_temp_image):
    """Фотография сбора должна быть преобразована в jpg."""

    uploaded = SimpleUploadedFile(
        'test.png',
        big_temp_image.read(),
        content_type='image/png',
    )
    request_image = RequestImage(request=family_request, image=uploaded)
    request_image.save()
    request_image.refresh_from_db()
    with request_image.image.open('rb') as img_file:
        img = Image.open(img_file)
        assert img.format == 'JPEG'
        assert img.width <= IMAGE_MAX_WIDTH
        assert img.height <= IMAGE_MAX_HEIGHT


def test_volunteer_avatar_is_compressed_and_converted(
    application_volunteer_data_without_avatar, big_temp_image, db
):
    uploaded = SimpleUploadedFile(
        'avatar.png',
        big_temp_image.read(),
        content_type='image/png',
    )
    application_volunteer_data_without_avatar['avatar'] = uploaded
    app = VolunteerApplication.objects.create(
        **application_volunteer_data_without_avatar
    )
    app.refresh_from_db()
    with app.avatar.open('rb') as img_file:
        img = Image.open(img_file)
        assert img.format == 'JPEG'
        assert img.width <= IMAGE_MAX_WIDTH
        assert img.height <= IMAGE_MAX_HEIGHT
