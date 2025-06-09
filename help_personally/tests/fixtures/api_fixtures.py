import pytest


@pytest.fixture
def index_page():
    return '/'


@pytest.fixture
def api_page():
    return 'api/v1/'


@pytest.fixture
def admin_page():
    return 'admin:index'
