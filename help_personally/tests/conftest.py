import shutil
import pytest

pytest_plugins = [
    'tests.fixtures.document_fixtures',
    'tests.fixtures.requisites_fixtures',
    'tests.fixtures.contacts_fixtures',
    'tests.fixtures.gallery_fixtures',
    'tests.fixtures.api_fixtures',
    'tests.fixtures.question_fixtures',
    'tests.fixtures.application_family_fixtures',
    'tests.fixtures.application_volunteer_fixtures',
    'tests.fixtures.donation_fixtures',
    'tests.fixtures.images_fixtures',
]

"""Для автоматического удаления загруженных тестами файлов картинок."""


@pytest.fixture(autouse=True)
def media_root_tmpdir(tmpdir_factory, settings):
    tmp_media = tmpdir_factory.mktemp('media')
    settings.MEDIAROOT = tmp_media
    yield
    shutil.rmtree(str(tmp_media))
