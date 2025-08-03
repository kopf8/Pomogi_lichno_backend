"""Валидаторы."""

import re
from datetime import datetime, date
from urllib.parse import urlparse

from django.core.exceptions import ValidationError
from django.core.validators import URLValidator

from .constants import (
    EMAIL_MAX_LENGTH,
    PASSWORD_MAX_LENGTH,
    DomainNames,
    CoordinateConstants,
    SizeFileImageConst,
)


def validate_username(username):
    """Проверка ФИО и города."""
    if not re.fullmatch(r'^[А-Яа-яЁё][А-Яа-яЁё\s\-]*$', username):
        raise ValidationError(
            'Поле должно начинаться с буквы и содержать кириллицу, пробел, -.'
        )
    return username


def validate_previous_org(org):
    """Проверка названия предыдущей организации."""
    if not re.fullmatch(r'^[А-Яа-яЁё][А-Яа-яЁё\d\s\-]*$', org):
        raise ValidationError(
            'Поле должно начинаться с буквы и содержать кириллицу, цифры, пробел, -.'
        )
    return org


def validate_customuser_username(username):
    """Проверка логина пользователя."""
    if not re.fullmatch(r'^[a-zA-Z][a-zA-Z0-9\_\.\-]{2,19}$', username):
        raise ValidationError(
            'Поле должно содержать 3-20 символов латиницы, цифр, точку, -, _.'
            'И начинаться с буквы.'
        )
    return username


def validate_family_name(family_name):
    if not re.fullmatch(r'^[A-Za-zА-Яа-яЁё][A-Za-zА-Яа-яЁё\s\.\-]+$', family_name):
        raise ValidationError(
            'Имя должно начинаться с буквы, иметь не менее 2 символов,'
            'допустимы точка, пробел и дефис.'
        )


def validate_email(email):
    """Проверка email."""
    if len(email) > EMAIL_MAX_LENGTH:
        raise ValidationError(
            f'Длина емайла не должна превышать {EMAIL_MAX_LENGTH} символов.'
        )
    return email


def validate_district(district):
    """Проверка района."""
    if not re.fullmatch(r'^[А-Яа-яЁё\s\-]+$', district):
        raise ValidationError('Поле может содержать кириллицу, пробел, дефис.')
    if re.fullmatch(r'^[^а-яА-ЯёЁ]*$', district):
        raise ValidationError('Поле должно содержать кириллицу.')
    return district


def validate_address(address):
    """Проверка адреса."""
    if not re.fullmatch(r'^[А-Яа-яЁё\d\s\,\.\-\/]+$', address):
        raise ValidationError(
            'Поле может содержать кириллицу, цифры, -, /, запятую, точку, пробел.'
        )
    if re.fullmatch(r'^[^а-яА-ЯёЁ]*$', address):
        raise ValidationError('Поле должно содержать кириллицу.')
    return address


def validate_situation(situation):
    """Проверка ситуации, а также текст комментария семьи,
    текст вопроса пользователя, описание, как помочь лично."""
    if re.fullmatch(r'^[^а-яА-ЯёЁ]*$', situation):
        raise ValidationError('Поле должно содержать кириллицу.')
    return situation


def validate_experience(experience):
    """Проверка предыдущего опыта волонтера."""
    if re.fullmatch(r'^[^а-яА-ЯёЁ]+$', experience):
        raise ValidationError('Поле должно содержать кириллицу.')
    return experience


class MaxLengthPasswordValidator:
    """Максимальная длина пароля."""

    def __init__(self, max_length=PASSWORD_MAX_LENGTH):
        """Установка максимальной длины."""
        self.max_length = max_length

    def validate(self, password, user=None):
        """Валидация."""
        if len(password) > self.max_length:
            raise ValidationError(
                f'Длина пароля не должна превышать {self.max_length} символов.'
            )

    def get_help_text(self):
        """Справка."""
        return f'Длина пароля не должна превышать {self.max_length} символов.'


def validate_social_url(value, expected_domain, service_name):
    """Универсальный валидатор URL для социальных сетей.

    Проверяет:
    - что значение не пустое и не состоит только из пробелов;
    - что значение является корректным URL;
    - что домен URL соответствует ожидаемому домену.

    Аргументы:
        value: str - Введённый URL.
        expected_domain: str - Ожидаемый домен (например, 't.me').
        service_name: str - Название сервиса для пользовательского сообщения об ошибке.
    """
    if not value or not value.strip():
        raise ValidationError(f'Ссылка на {service_name} не может быть пустой.')

    URLValidator()(value)
    parsed = urlparse(value)
    if parsed.netloc.lower() != expected_domain.lower():
        raise ValidationError(f'Ссылка должна вести на "{expected_domain}".')


def validate_telegram_url(value):
    """Валидатор для Telegram-ссылок.

    Проверяет, что URL указывает на допустимый домен t.me.
    Аргументы:
        value: str - Введённый URL.
    """
    validate_social_url(value, *DomainNames.TELEGRAM)


def validate_vk_url(value):
    """Валидатор для ссылок на ВКонтакте.

    Проверяет, что URL указывает на допустимый домен vk.com.
    Аргументы:
        value: str - Введённый URL.
    """
    validate_social_url(value, *DomainNames.VK)


def validate_youtube_url(value):
    """Валидатор для ссылок на YouTube.

    Проверяет, что URL указывает на допустимый домен youtube.com.
    Аргументы:
        value: str - Введённый URL.
    """
    validate_social_url(value, *DomainNames.YOUTUBE)


def validate_ok_url(value):
    """Валидатор для ссылок на Одноклассники.

    Проверяет, что URL указывает на допустимый домен ok.ru.
    Аргументы:
        value: str - Введённый URL.
    """
    validate_social_url(value, *DomainNames.OK)


def validate_pdf_size(value):
    if value.size > SizeFileImageConst.MAX_FILE_SIZE:
        raise ValidationError('Максимальный размер файла для загрузки = 50MB')


def validate_image_size(image):
    if image.size > SizeFileImageConst.MAX_IMAGE_SIZE:
        raise ValidationError(
            'Максимальный размер изображения должен быть не более 10МБ'
        )


def validate_member_name(name):
    """Валидатор для имени(name) в модели TeamMember.

    Проверяет, что имя:
    - содержит только буквы, пробелы и дефисы,
    - использует либо кириллицу, либо латиницу (но не обе одновременно),
    - не содержит подряд идущих пробелов.
    """
    if not re.fullmatch(r'^[А-Яа-яЁёA-Za-z\s]+$', name):
        raise ValidationError('Имя может содержать только буквы, пробелы и дефисы.')
    if '  ' in name:
        raise ValidationError('Имя не должно содержать более одного пробела подряд.')
    is_cyrillic = re.search(r'[А-Яа-яЁё]', name)
    is_latin = re.search(r'[A-Za-z]', name)
    if is_cyrillic and is_latin:
        raise ValidationError(
            'Имя не может содержать одновременно русские и латинские буквы.'
        )
    return name


def validate_accept_confidential_policy(value):
    if not value:
        raise ValidationError('Вы должны принять политику конфиденциальности.')
    return value


def validate_coordinates(value: str):
    """Проверяет, что строка имеет формат 'долгота,широта' с допустимыми значениями."""
    pattern = r'^-?\d{1,3}(?:\.\d+)?,\s*-?\d{1,3}(?:\.\d+)?$'
    if not re.match(pattern, value):
        raise ValidationError(
            'Координаты должны быть в формате "долгота,широта", '
            'например "37.044259,55.863803".'
        )
    try:
        lon_str, lat_str = value.split(',')
        lon = float(lon_str.strip())
        lat = float(lat_str.strip())
        if not (
            CoordinateConstants.LONGITUDE_MIN
            <= lon
            <= CoordinateConstants.LONGITUDE_MAX
            and CoordinateConstants.LATITUDE_MIN
            <= lat
            <= CoordinateConstants.LATITUDE_MAX
        ):
            raise ValidationError(
                'Координаты выходят за допустимые пределы широты и долготы.'
            )
    except ValueError:
        raise ValidationError('Некорректный формат координат.') from None


def validate_birthday(value: date):
    """Проверка совершеннолетие."""
    tdiff = datetime.now() - datetime.combine(value, datetime.min.time())
    years = tdiff.days // 365
    if years < 18:
        raise ValidationError('Недопустимое количество полных лет')


def validate_gap_in_value(value: str):
    """Проверка пробелов в номере телефона."""
    if ' ' in value:
        raise ValidationError('Value cannot contain spaces')


def validate_file_type(file):
    """Валидатор для проверки типа файла (изображения или PDF)."""
    allowed_extensions = (
        'jpg',
        'jpeg',
        'png',
        'gif',
        'bmp',
        'webp',
        'pdf',
    )
    file_extension = file.name.split('.')[-1].lower()
    if file_extension not in allowed_extensions:
        raise ValidationError(
            f'Неподдерживаемый формат файла. Разрешены: {", ".join(allowed_extensions)}'
        )
