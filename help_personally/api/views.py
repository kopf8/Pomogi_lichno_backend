from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Sum
from django.http import FileResponse
from django.shortcuts import get_object_or_404, get_list_or_404
from django.template.loader import render_to_string
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.mixins import CreateModelMixin
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import GenericViewSet
from django_filters.rest_framework import DjangoFilterBackend
import threading

from backend.models import (
    Requisites,
    Contacts,
    Reports,
    Document,
    AboutImage,
    Gallery,
    TeamMember,
    Blog,
    VolunteerApplication,
    FamilyApplication,
    BlogComment,
    SocialLink,
    Question,
    FamilyCardComments,
    FamilyRequest,
    MDContent,
    HelpedOffline,
    VkVideoLink,
    FrequentQuestion,
    HelpPersonally,
    ShareLink,
    Donation,
    Settings,
)
from .constants import (
    EmailConstants,
    SupportUsGalleryConstants,
    header_schema,
    NEED_HELP_TOO_SLICE,
    CITIES_NUMBER,
)

from .serializers import (
    RequisitesSerializer,
    ContactsSerializer,
    ReportsSerializer,
    DocumentSerializer,
    AboutImageSerializer,
    GalleryImageSerializer,
    GallerySerializer,
    TeamMemberSerializer,
    BlogSerializer,
    BlogDetailSerializer,
    VolunteerApplicationSerializer,
    FamilyApplicationSerializer,
    MDContentSerializer,
    BlogCommentSerializer,
    SocialLinkSerializer,
    QuestionSerializer,
    FamilyCommentsSerializer,
    FamilyRequestResultSerializer,
    HelpedOfflineSerializer,
    FamilyApplicationInListSerializer,
    VkVideoLinkSerializer,
    HelpedOnlineSerializer,
    FaqSerializer,
    HelpPersonallySerializer,
    NeedHelpTooSerializer,
    ShareLinkSerializer,
    ShareLinkIncrementSerializer,
    FamilyRequestSerializer,
    FamilyHistorySerializer,
    DonationSerializer,
    DonationListSerializer,
    SettingsSerializer,
)
from .pagination import (
    GalleryImagesPagination,
    BlogPagination,
    WhomWeHelpedPagination,
    FamilyApplicationsListPagination,
    FamilyRequestPagination,
)


class RequisitesViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для чтения Реквизитов."""

    queryset = Requisites.objects.all()
    serializer_class = RequisitesSerializer

    @action(detail=False, methods=['get'], url_path='download_pdf')
    def download_pdf(self, request):
        requisites = self.queryset.first()
        requisites.save()
        return FileResponse(
            requisites.pdf_file.open(),
            as_attachment=True,
            filename=f'{requisites.inn}_requisites.pdf',
        )


class ContactsViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения контактной информации (только чтение).

    Предоставляет эндпоинты:
    - `list`: список всех контактов;
    - `retrieve`: получение одного контакта по ID.
    - `by_type` — возвращает список контактов по заданному типу
      (например, 'coordinates').

    Использует сериализатор `ContactsSerializer`.
    """

    queryset = Contacts.objects.all()
    serializer_class = ContactsSerializer

    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @action(detail=False, url_path='type/(?P<contact_type>[^/.]+)')
    def by_type(self, request, contact_type=None):
        """Возвращает список контактов указанного типа.

        Параметры:
        - contact_type (str): тип контакта, например 'phone', 'email', 'coordinates'.
        """
        contacts = self.queryset.filter(contact_type=contact_type)
        if not contacts.exists():
            return Response(
                {'detail': 'Контакты не найдены.'},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = self.get_serializer(contacts, many=True)
        return Response(serializer.data)


class DocumentViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для чтения документов.

    Предоставляет следующие методы:
    - `list`: возвращает список всех документов;
    - `retrieve`: возвращает документ по его label."""

    lookup_field = 'label'
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer

    def retrieve(self, request, *args, **kwargs):
        """
        Метод retrieve для возврата всех объектов с указанным "label"
        (например, "inn" или "oferta").
        """
        label = kwargs.get(self.lookup_field)
        documents = get_list_or_404(self.get_queryset(), label=label)
        serializer = self.get_serializer(documents, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ReportsViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения отчетов (только чтение).

    Предоставляет эндпоинты:
    - `list`: список всех отчетов;
    - `retrieve`: получение одного отчета по ID.
    - `download`: скачивание отчета в формате PDF.

    Использует сериализатор `ReportsSerializer`."""

    queryset = Reports.objects.all().order_by('-year')
    serializer_class = ReportsSerializer

    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        report = self.get_object()
        return FileResponse(report.pdf_file, as_attachment=True)


class AboutImageViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для чтения изображения о фонде."""

    queryset = AboutImage.objects.all()
    serializer_class = AboutImageSerializer


class TeamMemberViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения членов команды (только чтение).

    Предоставляет эндпоинты:
    - `list`: список всех членов;
    - `retrieve`: получение члена команды по ID.

    Использует сериализатор `TeamMemberSerializer`.
    """

    queryset = TeamMember.objects.select_related('member_title').all()
    serializer_class = TeamMemberSerializer


class BlogViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения блога (только чтение)."""

    queryset = Blog.objects.all()
    pagination_class = BlogPagination

    def get_serializer_class(self):
        serializer_classes = {
            'retrieve': BlogDetailSerializer,
        }
        return serializer_classes.get(self.action, BlogSerializer)


class VolunteerApplicationViewSet(CreateModelMixin, GenericViewSet):
    """ViewSet для обработки заявок волонтёра."""

    queryset = VolunteerApplication.objects.all()
    serializer_class = VolunteerApplicationSerializer

    @swagger_auto_schema(
        operation_description=(
            'Создаёт новую заявку волонтёра. '
            'Принимает form-data.'
            'Отправляет письма-уведомления пользователю и администратору. '
            'Возвращает код 201 и headers.'
        ),
        request_body=VolunteerApplicationSerializer,
        responses={201: header_schema},
    )
    def create(self, request, *args, **kwargs):
        """
        Создаёт новую заявку волонтёра.
        Отправляет письма-уведомления пользователю и администратору.

        Args:
            request: HTTP-запрос с данными заявки.
            *args: Дополнительные аргументы.
            **kwargs: Дополнительные именованные аргументы.

        Returns:
            Response: {201: headers}.
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        volunteer_application = serializer.save()

        def send_mail_async():
            # Отправка email пользователю
            send_mail(
                subject=EmailConstants.VOLUNTEER,
                message='',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[volunteer_application.email],
                html_message=render_to_string(
                    'emails/notification_to_user.html',
                    {
                        'application': volunteer_application,
                        'title': EmailConstants.VOLUNTEER,
                        'text': EmailConstants.EMAIL_TO_VOLUNTEER,
                    },
                ),
            )

            # Отправка email администратору
            send_mail(
                subject=EmailConstants.VOLUNTEER_ADMIN,
                message='',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.ADMIN_EMAIL],
                html_message=render_to_string(
                    'emails/notification_to_admin.html',
                    {
                        'application': volunteer_application,
                        'title': EmailConstants.VOLUNTEER_ADMIN,
                    },
                ),
            )

        # запуск отправки писем в отдельном потоке, чтобы быстрее ответить клиенту
        # и не привязываться при ответе к результату отправки уведомлений
        thread = threading.Thread(target=send_mail_async)
        thread.start()

        headers = self.get_success_headers(serializer.data)
        return Response(status=status.HTTP_201_CREATED, headers=headers)


class FamilyApplicationViewSet(CreateModelMixin, GenericViewSet):
    """ViewSet для обработки заявок на получение помощи."""

    queryset = FamilyApplication.objects.all()
    serializer_class = FamilyApplicationSerializer

    @swagger_auto_schema(
        operation_description=(
            'Создаёт новую заявку на получение помощи. '
            'Отправляет письма-уведомления пользователю и администратору. '
            'Возвращает код 201 и headers.'
        ),
        responses={201: header_schema},
    )
    def create(self, request, *args, **kwargs):
        """
        Создаёт новую заявку на получение помощи.
        Отправляет письма-уведомления пользователю и администратору.

        Args:
            request: HTTP-запрос с данными заявки.
            *args: Дополнительные аргументы.
            **kwargs: Дополнительные именованные аргументы.

        Returns:
            Response: {201: headers}.
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        family_application = serializer.save()

        def send_mail_async():
            # Отправка email пользователю
            send_mail(
                subject=EmailConstants.FAMILY,
                message='',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[family_application.email],
                html_message=render_to_string(
                    'emails/notification_to_user.html',
                    {
                        'application': family_application,
                        'title': EmailConstants.FAMILY,
                        'text': EmailConstants.EMAIL_TO_FAMILY,
                    },
                ),
            )

            # Отправка email администратору
            send_mail(
                subject=EmailConstants.FAMILY_ADMIN,
                message='',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.ADMIN_EMAIL],
                html_message=render_to_string(
                    'emails/notification_to_admin.html',
                    {
                        'application': family_application,
                        'title': EmailConstants.FAMILY_ADMIN,
                    },
                ),
            )

        # запуск отправки писем в отдельном потоке, чтобы быстрее ответить клиенту
        # и не привязываться при ответе к результату отправки уведомлений
        thread = threading.Thread(target=send_mail_async)
        thread.start()

        headers = self.get_success_headers(serializer.data)
        return Response(status=status.HTTP_201_CREATED, headers=headers)


class BlogCommentViewSet(viewsets.ModelViewSet):
    """Вьюсет для комментариев к определенному блогу."""

    serializer_class = BlogCommentSerializer
    http_method_names = ['get', 'post']

    def get_queryset(self):
        blog = get_object_or_404(Blog, id=self.kwargs.get('blog_id'))
        return BlogComment.objects.filter(blog=blog).order_by('-created_at')

    def perform_create(self, serializer):
        blog = get_object_or_404(Blog, id=self.kwargs.get('blog_id'))
        return serializer.save(blog=blog)


class SocialLinkViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet для получения списка и деталей социальных ссылок.

    Этот ViewSet предоставляет только операции чтения (GET):
    - список всех социальных ссылок (list)
    - детальную информацию о конкретной социальной ссылке (retrieve)
    """

    queryset = SocialLink.objects.all()
    serializer_class = SocialLinkSerializer
    lookup_field = 'slug'


class QuestionViewSet(viewsets.ModelViewSet):
    """ViewSet для того чтобы пользователь мог задавать свои вопросы."""

    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    http_method_names = ['post']


class FamilyRequestResultViewSet(viewsets.GenericViewSet):
    """Вьюсет для отображения сборов средств.

    Вывод сборов (с изображениями и результатом) в галерее 'Кому помогли'.
    Возвращает только те объекты FamilyRequest, у которых publish_result == True
    и статус Завершен.
    """

    serializer_class = FamilyRequestResultSerializer
    pagination_class = WhomWeHelpedPagination
    http_method_names = ['get']

    def get_queryset(self):
        return FamilyRequest.objects.filter(
            status__in=[
                FamilyRequest.Status.DONE,
            ],
            publish_result=True,
        ).order_by('-created_at')

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class PhotoReportViewSet(viewsets.GenericViewSet):
    """Вьюсет для отображения 4 последних успешных сборов в галерее 'Фотоотчет'.

    Вывод только 4 последних завершенных сборов с активной галочкой
    публикации результатов (publish_result=True),
    отсортированных по дате создания (новые сначала).
    """

    serializer_class = FamilyRequestResultSerializer
    http_method_names = ['get']

    def get_queryset(self):
        return FamilyRequest.objects.filter(
            status__in=[
                FamilyRequest.Status.DONE,
            ],
            publish_result=True,
        ).order_by('-created_at')[:4]

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class SupportUsGalleryViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет галереи 'Нас поддерживают' страницы 'О фонде'."""

    queryset = Gallery.objects.all()
    serializer_class = GallerySerializer

    @swagger_auto_schema(
        operation_description='Получить из галереи (пагинация через offset/limit)',
        manual_parameters=[
            openapi.Parameter(
                name='limit',
                in_=openapi.IN_QUERY,
                description='Количество картинок на страницу (макс и по умолчанию = 6)',
                type=openapi.TYPE_INTEGER,
                default=SupportUsGalleryConstants.IMAGES_ON_PAGE,
            ),
            openapi.Parameter(
                name='offset',
                in_=openapi.IN_QUERY,
                description='Смещение (skip) для пагинации',
                type=openapi.TYPE_INTEGER,
                default=SupportUsGalleryConstants.PAGINATION_OFFSET,
            ),
        ],
    )
    @action(detail=True, methods=['get'])
    def images(self, request, pk=None):
        gallery = self.get_object()
        images_qs = gallery.images.all()
        paginator = GalleryImagesPagination()
        page = paginator.paginate_queryset(images_qs, request)
        serializer = GalleryImageSerializer(
            page,
            many=True,
            context={'request': request},
        )
        return paginator.get_paginated_response(serializer.data)


class MDContentViewSet(viewsets.ReadOnlyModelViewSet):
    """Получаем Markdown текст для страничек

    Предоставляет эндпоинты:
    - `list`: список всего контента для страниц
    - `retrieve`: получаем заголовок и сам текст
    """

    lookup_field = 'slug'
    queryset = MDContent.objects.all()
    serializer_class = MDContentSerializer


class HelpedOfflineViewSet(viewsets.ViewSet):
    """Вьюсет для блока "Помогли офлайн".

    Предусмотрен только метод GET.
    Выводит только последний объект (с актуальной информацией).
    Если объект не найден, то выдает словарь с нулевыми значениями."""

    def list(self, request):
        queryset = HelpedOffline.objects.all().order_by('-updated_at').first()
        serializer = HelpedOfflineSerializer(queryset)
        if queryset is None:
            return Response(
                [
                    {'count': 0, 'description': 'тонн продуктов передано'},
                    {'count': 0, 'description': 'семей получило помощь'},
                ]
            )
        return Response(serializer.data['stats'])


class FamilyApplicationsListViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для списка заявок и списка городов заявок."""

    queryset = FamilyApplication.objects.all()
    serializer_class = FamilyApplicationInListSerializer
    filter_backends = (DjangoFilterBackend,)
    filterset_fields = ('status', 'city')
    pagination_class = FamilyApplicationsListPagination

    @action(detail=False, methods=['get'], url_path='cities')
    def cities(self, request):
        cities = (
            self.get_queryset()
            .order_by('city')
            .values_list('city', flat=True)
            .distinct()[:CITIES_NUMBER]
        )
        return Response(list(cities))


class VkVideoLinkViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для модели VkVideoLink."""

    queryset = VkVideoLink.objects.all()
    serializer_class = VkVideoLinkSerializer

    @action(detail=False, methods=['get'], url_path='latest')
    def get_all_videos(self, request):
        """video_report/latest возвращает все видео."""
        queryset = self.get_queryset()[:4]
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class HelpedOnlineViewSet(viewsets.ViewSet):
    """Вьюсет для блока "Помогли онлайн"."""

    def list(self, request):
        serializer = HelpedOnlineSerializer(instance={})
        return Response(serializer.data['stats'])


class FaqViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для блока "Часто задаваемые вопросы" (только чтение)."""

    queryset = FrequentQuestion.objects.all()
    serializer_class = FaqSerializer
    filter_backends = (DjangoFilterBackend,)
    filterset_fields = ('slug',)


class PersonallyHelpViewSet(viewsets.ModelViewSet):
    """Вьюсет блока персональной помощи."""

    queryset = HelpPersonally.objects.all()
    serializer_class = HelpPersonallySerializer
    http_method_names = ['post']


class NeedHelpTooViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для блока 'Им тоже нужна помощь'.

    Показывает 10 семей, сортируя по статусу сборов:
    - сборы в процессе.
    """

    serializer_class = NeedHelpTooSerializer

    def get_queryset(self):
        return (
            FamilyRequest.objects.filter(
                status__in=[
                    FamilyRequest.Status.PROCESSING,
                ],
                publish_request=True,
            )
            .distinct()
            .order_by('id')[:NEED_HELP_TOO_SLICE]
        )

    def retrieve(self, request, *args, **kwargs):
        return Response(
            {'detail': 'Метод не поддерживается.'},
            status=status.HTTP_405_METHOD_NOT_ALLOWED,
        )


class ShareLinkViewSet(APIView):
    """API endpoint для функционала "Поделиться".

    GET /share/ - возвращает все объекты ShareLink и общий счетчик
    PATCH /share/ - увеличивает счетчик для объекта с указанным icon
    """

    http_method_names = ['get', 'patch']

    def get(self, request):
        """Возвращает список всех ссылок для "поделиться"
        с общим количеством поделившихся."""

        queryset = ShareLink.objects.all()

        if not queryset.exists():
            return Response(
                {
                    'icons_links': [],
                    'total_count': 0,
                    'message': 'Объекты иконок-ссылок не найдены в БД',
                },
                status=status.HTTP_200_OK,
            )

        serializer = ShareLinkSerializer(queryset, many=True)

        total_count = queryset.aggregate(total=Sum('count'))['total'] or 0

        response_data = {'icons_links': serializer.data, 'total_count': total_count}
        return Response(response_data, status=status.HTTP_200_OK)

    @swagger_auto_schema(
        operation_summary='Увеличить count',
        operation_description='Увеличивает счетчик count для объекта с указанным icon.',
        request_body=ShareLinkIncrementSerializer,
        responses={
            200: openapi.Response(
                description='Счётчик count для объекта с '
                'запрошенной icon увеличен на 1',
                schema=ShareLinkSerializer,
            ),
            400: openapi.Response(description='Валидация завершилась с ошибкой'),
            404: openapi.Response(description='Объект с запрошенной icon не найден'),
        },
    )
    def patch(self, request):
        """Увеличивает счетчик count для объекта с указанным icon."""
        serializer = ShareLinkIncrementSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                {
                    'error': 'Валидация завершилась с ошибкой',
                    'details': serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        icon = serializer.validated_data['icon']

        try:
            share_link = ShareLink.objects.get(icon=icon)
            share_link.count += 1
            share_link.save(update_fields=['count'])

            updated_serializer = ShareLinkSerializer(share_link)
            return Response(
                {
                    'message': f'Счётчик для {share_link.label} увеличен на 1',
                    'data': updated_serializer.data,
                },
                status=status.HTTP_200_OK,
            )

        except ShareLink.DoesNotExist:
            return Response(
                {'error': f'Объект с иконкой "{icon}" не найден'},
                status=status.HTTP_404_NOT_FOUND,
            )


class FamilyRequestViewSet(viewsets.ModelViewSet):
    """Вьюсет для страницы запроса средств, в которой карточка семьи,
    фотографии, история, комментарии. Также для главной страницы."""

    serializer_class = FamilyRequestSerializer
    http_method_names = ['get']
    pagination_class = FamilyRequestPagination

    def get_queryset(self):
        # Оставляем только объекты, где галочка стоит
        # и статус сбора - Активный (PROCESSING)
        return FamilyRequest.objects.filter(
            status__in=[
                FamilyRequest.Status.PROCESSING,
            ],
            publish_request=True,
        )

    def get_serializer_class(self):
        if self.action == 'comments':
            return FamilyCommentsSerializer
        return super().get_serializer_class()

    @action(detail=True, methods=('get',), url_path='history')
    def history(self, request, pk=None):
        family_request = self.get_object()
        history = (
            family_request.family.history
        )  # получаем историю из связанной FamilyCard
        serializer = FamilyHistorySerializer({'history': history})
        return Response(serializer.data)

    @action(
        detail=True,
        methods=(
            'get',
            'post',
        ),
        url_path='comments',
        http_method_names=['get', 'post'],
    )
    def comments(self, request, pk=None):
        """Комментарии к семье."""
        family_request = self.get_object()
        if request.method == 'GET':
            comments = FamilyCardComments.objects.filter(
                family=family_request.family
            ).order_by('-created_at')
            serializer = self.get_serializer(comments, many=True)
            return Response(serializer.data)
        else:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid(raise_exception=True):
                serializer.save(family=family_request.family)
                return Response(serializer.data, status=status.HTTP_201_CREATED)


class DonationViewSet(CreateModelMixin, GenericViewSet):
    """ViewSet для обработки платежа когда он приходит на эндпоинт от юкассы."""

    queryset = Donation.objects.all()
    serializer_class = DonationSerializer

    @swagger_auto_schema(
        operation_description=(
            'Создаёт новый платеж когда он приходит на эндпоинт от юкассы. '
            'Возвращает код 200 и headers.'
        ),
        responses={200: header_schema},
    )
    def create(self, request, *args, **kwargs):
        """
        Создаёт новый платеж когда он приходит на эндпоинт от юкассы.

        Args:
            request: HTTP-запрос с данными платежа.
            *args: Дополнительные аргументы.
            **kwargs: Дополнительные именованные аргументы.

        Returns:
            Response: {200: headers}.
        """
        if request.data.get('event') == 'payment.succeeded':
            serializer = self.get_serializer(data=request.data.get('object'))
            serializer.is_valid(raise_exception=True)
            serializer.save()
            headers = self.get_success_headers(serializer.data)
            return Response(status=status.HTTP_200_OK, headers=headers)
        else:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class DonationListViewSet(viewsets.ViewSet):
    """
    Вью для донатов.
    Предоставляет только метод GET, выводит последние 10 записей,
    не позволяя получать доступ к отдельным объектам по URL.
    """

    def list(self, request):
        queryset = Donation.objects.order_by('-id')[:10]

        serializer = DonationListSerializer(queryset, many=True)

        return Response(serializer.data)


class FrontendSettingsViewSet(viewsets.ReadOnlyModelViewSet):
    """Просмотр настроек фронтенда."""

    queryset = Settings.objects.filter(scope=Settings.FRONTEND)
    serializer_class = SettingsSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        data = {item.key: item.value for item in queryset}
        return Response(data)
