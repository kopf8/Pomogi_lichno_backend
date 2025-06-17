from django.apps import apps


def get_verbose_name(model_name, field_name):
    """Вспомогательная функция, которая возвращает verbose_name."""
    model_class = apps.get_model(app_label='backend', model_name=model_name)
    field_instance = model_class._meta.get_field(field_name)
    verbose_name = field_instance.verbose_name
    return verbose_name


def get_models_fields():
    """Вспомогательная функция, которая возвращает поля моделей."""
    backend_app = apps.get_app_config('backend')
    models_fields = []
    for model in backend_app.get_models():
        if model.__name__ not in ('CustomUser',):
            a_model_fields = model._meta.get_fields()
            for field in a_model_fields:
                models_fields.append((model.__name__, field))
    return models_fields


def pytest_generate_tests(metafunc):
    """Хук для генерации параметров."""
    if 'model_field' in metafunc.fixturenames:
        params = metafunc.module.get_models_fields()
        metafunc.parametrize('model_field', params)


def test_field(model_field):
    """Сравнивает verbose и имя поля модели."""
    model_name, field = model_field
    if hasattr(field, 'verbose_name') and field.name != 'id':
        verbose_name = get_verbose_name(model_name, field.name)
        assert field.name != verbose_name, (
            f'Проверьте verbose_name у поля {field.name} модели {model_name}.'
        )
    else:
        print('Field has now verbose name or its name "id".')
