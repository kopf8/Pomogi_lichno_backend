from django.urls import reverse
import pytest

from backend.models import QuestionBlock


@pytest.fixture
def question_block():
    return QuestionBlock.objects.create(label='Заголовок', content='Контент')


@pytest.fixture
def question_block_list_url():
    return reverse('api:question_block-list')


@pytest.fixture
def question_block_retrieve_url(question_block):
    return reverse('api:question_block-detail', args=(question_block.id,))
