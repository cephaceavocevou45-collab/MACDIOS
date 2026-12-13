from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView


def routes_documentation_api(est_production):
    """Expose le schéma et les interfaces de documentation uniquement hors production."""
    if est_production:
        return []
    return [
        path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
        path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
        path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
    ]


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/admin/", include("commerce.admin_urls")),
    path("api/", include("commerce.urls")),
]

urlpatterns += routes_documentation_api(settings.EST_PRODUCTION)

if settings.LOGO_LOCAL_DEVELOPPEMENT:
    from django.conf.urls.static import static

    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
