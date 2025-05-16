from rest_framework import serializers

from backend.models import Requisites


class RequisitesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Requisites
        fields = (
            'name',
            'inn',
            'kpp',
            'ogrn',
            'current_account',
            'bik',
            'executive_director',
            'email',
            'correspondent_account',
            'address',
        )


# class DocumentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Document
#         fields = (
#             'name',
#             'image',
#         )
