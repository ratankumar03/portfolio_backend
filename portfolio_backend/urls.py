"""
URL configuration for portfolio_backend project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse

def root_view(request):
    return JsonResponse({
        'message': 'Ratan Kumar Majhi - Portfolio API',
        'version': '1.0.0',
        'endpoints': {
            'portfolio_data': '/api/portfolio-data/',
            'contact': '/api/contact/',
            'log_visitor': '/api/log-visitor/',
            'visitor_stats': '/api/visitor-stats/',
            'admin': '/admin/',
        },
        'status': 'active'
    })

urlpatterns = [
    path('', root_view, name='root'),
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
