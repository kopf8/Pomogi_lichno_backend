from rest_framework import serializers

from backend.models import (
    Requisites,
    Contacts,
    QuestionBlock,
    Reports
)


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


class ContactsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contacts
        fields = (
            'contact_type',
            'label',
            'details',
        )

    def to_representation(self, instance):
        data = super().to_representation(instance)

        if instance.contact_type == 'address':
            data['latitude'] = instance.latitude
            data['longitude'] = instance.longitude

        return data


class QuestionBlockSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuestionBlock
        fields = (
            'label',
            'content',
        )


# class DocumentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Document
#         fields = (
#             'name',
#             'image',
#         )


class ReportsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reports
        fields = (
            'year',
            'pdf_file',
            'uploaded_at',
            'file_size',
        )
