from backend.models import (
    Contacts,
    Reports,
    Document,
    AboutImage,
    Requisites,
    TeamMember,
    Gallery,
    GalleryImage,
    Blog,
    VolunteerApplication,
    FamilyApplication,
    MDContent,
    BlogComment,
    SocialLink,
    Question,
    FamilyCardComments,
    FamilyRequest,
    HelpedOffline,
    VkVideoLink,
    HelpedOnline,
    Status,
)
from rest_framework import serializers
from django.urls import reverse

from backend.utils import HelpedOnlineHelper


class RequisitesSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Requisites."""

    class Meta:
        model = Requisites
        fields = (
            'name',
            'inn',
            'kpp',
            'ogrn',
            'current_account',
            'bik',
            'bank',
            'executive_director',
            'email',
            'correspondent_account',
            'address',
        )


class ContactsSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Contacts.

    Сериализует поля `contact_type`, `title` и `details`.
    """

    class Meta:
        model = Contacts
        fields = (
            'contact_type',
            'title',
            'details',
        )

    def to_representation(self, instance):
        """Расширяет представление сериализованных данных.

        Если тип контакта — 'address', добавляет координаты.

        Аргументы:
            instance (Contacts): Экземпляр модели контакта.

        Возвращает:
            dict: Словарь с сериализованными данными.
        """
        data = super().to_representation(instance)

        if instance.contact_type == 'link':
            data['url'] = instance.url
        return data


class DocumentSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Document."""

    class Meta:
        model = Document
        fields = (
            'name',
            'original_image',
            'thumbnail',
        )


class ReportsSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Reports."""

    class Meta:
        model = Reports
        fields = (
            'year',
            'pdf_file',
            'created_at',
            'file_size',
        )


class AboutImageSerializer(serializers.ModelSerializer):
    """Сериализатор для модели AboutImage."""

    class Meta:
        model = AboutImage
        fields = (
            'id',
            'image',
            'title',
        )


class GalleryImageSerializer(serializers.ModelSerializer):
    """Сериализатор картинок галереи 'Нас поддерживают' страницы 'О фонде'."""

    class Meta:
        model = GalleryImage
        fields = (
            'id',
            'image_file',
            'link',
            'title',
        )


class GallerySerializer(serializers.ModelSerializer):
    """Сериализатор галереи 'Нас поддерживают' страницы 'О фонде'."""

    images = GalleryImageSerializer(many=True, read_only=True)

    class Meta:
        model = Gallery
        fields = (
            'id',
            'title',  # Нас поддерживают
            'images',
        )


class TeamMemberSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели TeamMember.

    Сериализует поля `name` (Имя), `member_title` (Должность) и `photo` (Фотография).
    """

    member_title = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = TeamMember
        fields = (
            'name',
            'member_title',
            'photo',
        )


class BaseBlogSerializer(serializers.ModelSerializer):
    """Базовый сериализатор для модели Blog с универсальным полем link."""

    created_at = serializers.DateField(format='%d %B %Y', read_only=True)
    link = serializers.SerializerMethodField()

    def get_link(self, obj):
        request = self.context.get('request')
        url = reverse('api:blog-detail', args=[obj.id])
        return request.build_absolute_uri(url)


class BlogSerializer(BaseBlogSerializer):
    """Сериализатор для списка блогов."""

    class Meta:
        model = Blog
        fields = ('id', 'title', 'image', 'created_at', 'link')


class BlogCommentSerializer(serializers.ModelSerializer):
    """Сериализатор для комментариев для блога."""

    created_at = serializers.DateTimeField(format='%d %B %Y %H:%M')

    class Meta:
        model = BlogComment
        fields = (
            'id',
            'name',
            'text',
            'created_at',
        )


class BlogDetailSerializer(BaseBlogSerializer):
    """Детальный сериализатор для блога."""

    comments = BlogCommentSerializer(many=True, read_only=True)

    class Meta:
        model = Blog
        fields = ('id', 'title', 'image', 'text', 'created_at', 'link', 'comments')


class VolunteerApplicationSerializer(serializers.ModelSerializer):
    """Сериализатор для модели VolunteerApplication."""

    class Meta:
        model = VolunteerApplication
        fields = (
            'first_name',
            'last_name',
            'middle_name',
            'phone',
            'email',
            'city',
            'birth_date',
            'avatar',
            'work',
            'previous_org',
            'experience',
            'accept_confidential_policy',
        )


class FamilyCommentsSerializer(serializers.ModelSerializer):
    """Сериализатор для комментариев для семьи."""

    created_at = serializers.DateTimeField(format='%d %B %Y %H:%M')

    class Meta:
        model = FamilyCardComments
        fields = (
            'id',
            'name',
            'text',
            'created_at',
        )


class FamilyApplicationSerializer(serializers.ModelSerializer):
    """Сериализатор для модели FamilyApplication."""

    class Meta:
        model = FamilyApplication
        fields = (
            'first_name',
            'last_name',
            'middle_name',
            'phone',
            'email',
            'city',
            'district',
            'address',
            'situation',
            'status',
        )


class MDContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = MDContent
        fields = (
            'title',
            'slug',
            'text',
        )


class SocialLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialLink
        fields = ('label', 'link', 'icon', 'slug')


class QuestionSerializer(serializers.ModelSerializer):
    """
    Сериализатор для вопросов пользователей.
    """

    class Meta:
        model = Question
        fields = (
            'first_name',
            'last_name',
            'middle_name',
            'phone',
            'email',
            'city',
            'question',
            'accept_confidential_policy',
        )


class FamilyRequestResultSerializer(serializers.ModelSerializer):
    """Сериализатор для вывода сборов средств.

    Сборы выводятся (с изображениями и результатом) на странице 'Кому помогли'.
    """

    images = serializers.SerializerMethodField()
    text = serializers.CharField(source='result_text')

    class Meta:
        model = FamilyRequest
        fields = (
            'images',
            'text',
        )

    def get_images(self, obj):
        request = self.context.get('request')
        images = obj.images.all()
        return {
            request.build_absolute_uri(image.image.url)
            for image in images
            if image.image and hasattr(image.image, 'url')
        }


class HelpedOfflineSerializer(serializers.ModelSerializer):
    """Сериализатор для вывода информации в блоке "Помогли офлайн"."""

    stats = serializers.SerializerMethodField()

    class Meta:
        model = HelpedOffline
        fields = ('stats',)

    def get_stats(self, obj):
        return [
            {'count': obj.tons_donated, 'description': obj.get_tons_text()},
            {'count': obj.families_helped, 'description': obj.get_families_text()},
        ]


class FamilyApplicationInListSerializer(serializers.ModelSerializer):
    """Сериализатор для списка заявок."""

    full_name = serializers.SerializerMethodField()

    class Meta:
        model = FamilyApplication
        fields = (
            'id',
            'city',
            'full_name',
            'status',
        )

    def get_full_name(self, obj):
        middle_initial = f'{obj.middle_name[0]}.' if obj.middle_name else ''
        return f'{obj.first_name} {obj.last_name} {middle_initial}'.strip()


class VkVideoLinkSerializer(serializers.ModelSerializer):
    """Сериализатор для модели VkVideoLink."""

    class Meta:
        model = VkVideoLink
        fields = ('title', 'link', 'order', 'uploaded_at', 'count', 'thumbnail_preview')


class HelpedOnlineSerialize(serializers.Serializer):
    """Сериализатор для вывода информации в блоке "Помогли офлайн"."""

    def to_representation(self, instance):
        new_in_count = (
            FamilyApplication.objects.filter(status=Status.NEW_IN).count()
            if FamilyApplication.objects.exists()
            else 0
        )
        completed_count = FamilyApplication.objects.filter(
            status=Status.COMPLETED
        ).count()
        tons_donated = (
            HelpedOnline.objects.first().tons_donated
            if HelpedOnline.objects.exists()
            else 0
        )

        return [
            {
                'count': new_in_count,
                'description': HelpedOnlineHelper.get_applications_received(
                    new_in_count
                ),
            },
            {
                'count': completed_count,
                'description': HelpedOnlineHelper.get_applications_processed(
                    completed_count
                ),
            },
            {
                'count': tons_donated,
                'description': HelpedOnlineHelper.get_tons_text(tons_donated),
            },
        ]
