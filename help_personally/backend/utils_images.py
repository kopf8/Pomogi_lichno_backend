from PIL import Image
from django.core.files.base import ContentFile
from io import BytesIO

from backend.constants import (
    IMAGE_MAX_WIDTH,
    IMAGE_MAX_HEIGHT,
    IMAGE_QUALITY,
)


def process_image(
    image_field_file,
    max_size=(IMAGE_MAX_WIDTH, IMAGE_MAX_HEIGHT),
    quality=IMAGE_QUALITY,
):
    """
    Сжимает и конвертирует изображение в jpg с сохранением пропорций.
    Уменьшает, только если хотя бы одна сторона больше max_size.
    Возвращает django ContentFile с готовым результатом и новое имя файла.
    """
    img: Image.Image = Image.open(image_field_file)
    if img.mode != 'RGB':
        img = img.convert('RGB')
    if img.width > max_size[0] or img.height > max_size[1]:
        img.thumbnail(max_size, Image.Resampling.LANCZOS)
    buffer = BytesIO()
    img.save(buffer, format='JPEG', quality=quality, optimize=True)
    buffer.seek(0)
    original_name = image_field_file.name
    name = original_name.rsplit('.', 1)[0] + '.jpg'
    return ContentFile(buffer.read()), name
