from rest_framework import serializers
from django.urls import reverse
from backend.utils import HelpedOnlineHelper
from django.db.models import F, Sum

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
    FrequentQuestion,
    HelpPersonally,
    FamilyCard,
    ShareLink,
    FamilyImage,
    Donation,
    Settings,
    Status,
)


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
            'id',
            'label',
            'show_on_docs_page',
            'name',
            'original_file',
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

    created_at = serializers.DateTimeField(format='%d.%m.%Y', read_only=True)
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

    created_at = serializers.DateTimeField(format='%d %B %Y %H:%M', read_only=True)

    class Meta:
        model = BlogComment
        fields = (
            'id',
            'name',
            'text',
            'email',
            'created_at',
            'accept_confidential_policy',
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

    def validate(self, data):
        """Валидация для предотвращения дублирования активных заявок."""
        phone = data.get('phone')
        email = data.get('email')

        active_application_by_phone = VolunteerApplication.objects.filter(
            phone=phone, is_in_work=True
        ).exists()

        active_application_by_email = VolunteerApplication.objects.filter(
            email=email, is_in_work=True
        ).exists()

        if active_application_by_phone:
            raise serializers.ValidationError(
                {
                    'phone': (
                        'Уже существует активная заявка волонтёра '
                        'с этим номером телефона.'
                    )
                }
            )

        if active_application_by_email:
            raise serializers.ValidationError(
                {'email': 'Уже существует активная заявка волонтёра с этим email.'}
            )

        return data


class FamilyCommentsSerializer(serializers.ModelSerializer):
    """Сериализатор для комментариев для семьи."""

    created_at = serializers.DateTimeField(format='%d %B %Y %H:%M', read_only=True)

    class Meta:
        model = FamilyCardComments
        fields = (
            'id',
            'name',
            'email',
            'text',
            'created_at',
            'accept_confidential_policy',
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
            'accept_confidential_policy',
        )

    def validate(self, data):
        """Валидация для предотвращения дублирования активных заявок."""
        phone = data.get('phone')
        email = data.get('email')

        active_application_by_phone = FamilyApplication.objects.filter(
            phone=phone, status=Status.NEW_IN
        ).exists()

        active_application_by_email = FamilyApplication.objects.filter(
            email=email, status=Status.NEW_IN
        ).exists()

        if active_application_by_phone:
            raise serializers.ValidationError(
                {'phone': 'Уже существует активная заявка с этим номером телефона.'}
            )

        if active_application_by_email:
            raise serializers.ValidationError(
                {'email': 'Уже существует активная заявка с этим email.'}
            )

        return data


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


class HelpedOnlineSerializer(serializers.Serializer):
    """Сериализатор для вывода информации в блоке "Помогли онлайн"."""

    stats = serializers.SerializerMethodField()

    def get_stats(self, obj):
        return HelpedOnlineHelper.get_statistics()


class FaqSerializer(serializers.ModelSerializer):
    """Сериализатор для модели FrequentQuestion."""

    class Meta:
        model = FrequentQuestion
        fields = (
            'id',
            'slug',
            'question',
            'answer',
        )


class HelpPersonallySerializer(serializers.ModelSerializer):
    """Сериализатор заявки персональной помощи."""

    class Meta:
        model = HelpPersonally
        fields = (
            'id',
            'first_name',
            'middle_name',
            'last_name',
            'phone',
            'email',
            'city',
            'family',
            'description_help',
            'accept_confidential_policy',
        )


class NeedHelpTooSerializer(serializers.ModelSerializer):
    """Сериализатор для блока 'Им тоже нужна помощь'."""

    image = serializers.SerializerMethodField()
    family_name = serializers.SerializerMethodField()

    class Meta:
        model = FamilyRequest
        fields = ('id', 'family_name', 'image')

    def get_family_name(self, obj):
        return obj.family.family_name

    def get_image(self, obj):
        request = self.context.get('request')
        family_image = obj.family.images.order_by('id').first()
        return request.build_absolute_uri(family_image.image.url)


class FamilyImageSerializer(serializers.ModelSerializer):
    """Сериализатор фотографий семьи, отображающихся в сборе средств."""

    image = serializers.ImageField(
        required=True,
        use_url=True,
    )

    class Meta:
        model = FamilyImage
        fields = (
            'id',
            'image',
            'title',
        )


class FamilyRequestSerializer(serializers.ModelSerializer):
    """Сериализатор для сбора средств."""

    family_id = serializers.SerializerMethodField()
    family_name = serializers.SerializerMethodField()
    progress_text = serializers.SerializerMethodField()
    help_link = serializers.SerializerMethodField()
    history_link = serializers.SerializerMethodField()
    images = serializers.SerializerMethodField()
    comments = serializers.SerializerMethodField()
    current_amount = serializers.SerializerMethodField()

    class Meta:
        model = FamilyRequest
        fields = (
            'id',
            'family_id',
            'family_name',
            'total_amount',
            'current_amount',
            'header',
            'description',
            'progress_text',
            'help_link',
            'history_link',
            'images',
            'comments',
        )

    def get_family_id(self, obj):
        return obj.family.id

    def get_family_name(self, obj):
        return obj.family.family_name

    def get_help_link(self, obj):
        return reverse('api:family_request-detail', kwargs={'pk': obj.id})

    def get_history_link(self, obj):
        return reverse('api:family_request-detail', kwargs={'pk': obj.id}) + '#history/'

    def get_comments(self, obj):
        return reverse('api:family_request-detail', kwargs={'pk': obj.id}) + 'comments/'

    def get_images(self, obj):
        # Получаем все фотографии семьи
        photos = FamilyImage.objects.filter(family=obj.family)
        request = self.context.get('request')
        return FamilyImageSerializer(
            photos, many=True, context={'request': request}
        ).data

    def get_current_amount(self, obj):
        value__sum = Donation.objects.filter(family_request=obj.id).aggregate(
            Sum(F('value'))
        )
        return float(value__sum['value__sum']) if value__sum['value__sum'] else None

    def get_progress_text(self, obj):
        value__sum = Donation.objects.filter(family_request=obj.id).aggregate(
            Sum(F('value'))
        )
        value = float(value__sum['value__sum']) if value__sum['value__sum'] else None
        return f'Уже собрано {value} из {obj.total_amount} ₽'


class FamilyHistorySerializer(serializers.Serializer):
    history = serializers.CharField()


class ShareLinkSerializer(serializers.ModelSerializer):
    """Сериализатор для модели ShareLink."""

    class Meta:
        model = ShareLink
        fields = ('label', 'link', 'icon', 'count')
        read_only_fields = ('link', 'count')

    def validate(self, data):
        """Валидирует объект."""
        instance = ShareLink(**data)
        instance.clean()
        return data


class ShareLinkIncrementSerializer(serializers.Serializer):
    """Сериализатор для PATCH-запросов увеличения счетчика shares."""

    icon = serializers.ChoiceField(
        choices=list(ShareLink.ICON_CHOICES.keys()),
        required=True,
        error_messages={
            'required': 'Параметр icon обязателен в PATCH-запросе.',
            'invalid_choice': 'Выбрана неправильная иконка.',
        },
    )

    def validate_icon(self, value):
        """Проверяет наличие иконки в БД."""
        if not ShareLink.objects.filter(icon=value).exists():
            raise serializers.ValidationError(
                f'Объект с иконкой "{value}" не найден в БД'
            )
        return value


class FamilySerializer(serializers.ModelSerializer):
    class Meta:
        model = FamilyCard


class DonationSerializer(
    serializers.ModelSerializer,
):
    """Сериализатор для модели Donation."""

    id = serializers.CharField(
        source='yookassa_payment_id',
    )
    created_at = serializers.CharField(
        source='yookassa_created_at',
    )
    amount = serializers.DictField(
        required=False,
    )
    metadata = serializers.DictField(
        required=False,
    )

    class Meta:
        model = Donation
        fields = (
            'id',
            'created_at',
            'amount',
            'metadata',
            'status',
            'description',
            'value',
            'family_request',
            'first_name',
            'payment_method',
        )

    def to_internal_value(self, data):
        metadata = data['metadata']
        if not metadata or 'family_request_id' not in metadata:
            family_request_id = []
        else:
            family_request_id = (
                [metadata.get('family_request_id')]
                if metadata.get('family_request_id')
                else []
            )
        if not metadata or 'first_name' not in metadata:
            first_name = 'Анонимно'
        else:
            first_name = metadata.get('first_name') if metadata else 'Анонимно'
        internal_value = {
            'id': data.get('id'),
            'created_at': data.get('created_at'),
            'status': data.get('status'),
            'value': data.get('amount').get('value'),
            'currency': data.get('amount').get('currency'),
            'description': data.get('description'),
            'family_request': family_request_id,
            'first_name': first_name,
            'payment_method': data.get('payment_method').get('type'),
        }
        return super().to_internal_value(internal_value)


class NotificationSerializer(serializers.Serializer):
    object = DonationSerializer()

    class Meta:
        fields = (
            'type',
            'event',
            'object',
        )


class DonationListSerializer(serializers.ModelSerializer):
    """Сериализатор для трех полей из модели Donation."""

    class Meta:
        model = Donation
        fields = ('payment_method', 'first_name', 'value')


class SettingsSerializer(serializers.ModelSerializer):
    """Сериализатор настроек key=value."""

    class Meta:
        model = Settings
        fields = ['key', 'value']
