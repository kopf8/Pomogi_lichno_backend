import pytest


@pytest.mark.django_db
def test_create_question(client, url_question_list, question_data):
    response = client.post(url_question_list, question_data)
    assert response.status_code == 201, (
        f'POST-запрос должен вернуть 201 CREATED, {response.status_code}'
    )


@pytest.mark.django_db
def test_missing_field_question(client, url_question_list, empty_field_data):
    response = client.post(url_question_list, empty_field_data)
    assert response.status_code == 400, ('BadRequest', {response.status_code})


@pytest.mark.django_db
def test_get_method_not_allowed(client, url_question_list, question_data):
    response = client.get(url_question_list, question_data)
    assert response.status_code == 405, 'Method Not Allowed'


@pytest.mark.django_db
def test_serialization_fields(client, url_question_list, question_data):
    response = client.post(url_question_list, question_data)

    data = response.json()
    for field in [
        'first_name',
        'last_name',
        'middle_name',
        'phone',
        'email',
        'city',
        'question',
        'accept_confidential_policy',
    ]:
        assert field in data


# @pytest.mark.django_db
# def test_str_method_of_question(str_question):
#     expected_str = f'{str_question.first_name}
#                     {str_question.last_name}: {str_question.question[:50]}'
#     assert str(str_question) == expected_str
#
#
# @pytest.mark.django_db
# def test_create_question_duplicate_phone(client, url_question_list,
#                                           question_data, create_question):
#     data = question_data.copy()
#     data['email'] = 'new_email@gmail.com'
#
#     response = client.post(url_question_list, data)
#     assert response.status_code == 400,f'ожидает 400 у вас {response.status_code}'
