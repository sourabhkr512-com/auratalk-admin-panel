from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from apps.reports.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),

    # Custom admin dashboard pages
    path('', dashboard, name='dashboard'),

    # API
    path('api/', include('apps.users.api_urls')),
    path('api/', include('apps.partners.api_urls')),
    path('api/', include('apps.calls.api_urls')),
    path('api/', include('apps.wallet.api_urls')),
    path('api/', include('apps.payments.api_urls')),
    path('api/', include('apps.notifications.api_urls')),
    path('api/', include('apps.settings_app.api_urls')),
    path('api/', include('apps.reports.api_urls')),

    # API docs
    path('api/schema/', include('apps.reports.schema_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
