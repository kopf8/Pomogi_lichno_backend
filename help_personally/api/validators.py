from django.core.exceptions import ValidationError

from backend.constants import MAX_FILE_SIZE


def validate_pdf_size(value):
    filesize = value.size
    if filesize > MAX_FILE_SIZE:
        raise ValidationError("Максимальный размер файла для загрузки = 50MB")
