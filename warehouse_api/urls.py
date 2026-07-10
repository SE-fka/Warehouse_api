from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Warehouse Inventory API",
        default_version='v1',
        description="""
        # Warehouse Inventory Management System API
        
        This API provides comprehensive inventory management for warehouse operations.
        
        ## Authentication
        Most endpoints require JWT authentication. Obtain a token via `/api/token/`.
        
        ## Roles
        - **Admin**: Full access to all endpoints
        - **Staff**: Read-only access for most endpoints, can update quantities
        
        ## Features
        - Product management with categories
        - Inventory quantity tracking
        - Media upload (images/videos)
        - Audit logging
        - Role-based access control
        """,
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="contact@warehouse.local"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # API endpoints
    path('api/', include('apps.accounts.urls')),
    path('api/', include('apps.inventory.urls')),
    path('api/', include('apps.audit.urls')),
    
    # Swagger documentation
    re_path(r'^swagger/$', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    re_path(r'^redoc/$', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    re_path(r'^swagger.json$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)