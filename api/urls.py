from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'contact', views.ContactMessageViewSet, basename='contact')

urlpatterns = [
    path('', include(router.urls)),
    path('portfolio-data/', views.get_portfolio_data, name='portfolio-data'),
    path('log-visitor/', views.log_visitor, name='log-visitor'),
    path('visitor-stats/', views.get_visitor_stats, name='visitor-stats'),
    path('admin-login/', views.admin_login, name='admin-login'),
    path('update-portfolio/', views.update_portfolio_data, name='update-portfolio'),
    path('upload-skill-image/', views.upload_skill_image, name='upload-skill-image'),
    path('upload-profile-image/', views.upload_profile_image, name='upload-profile-image'),
    path('upload-orbit-icon/', views.upload_orbit_icon, name='upload-orbit-icon'),
    path('upload-resume/', views.upload_resume, name='upload-resume'),
]
