from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from Home import views

# Consolidated URL patterns for the Home app. Keep blog detail under
# the `blog/<slug>/` path to avoid clashing with other top-level routes.
urlpatterns = [
    path('', views.index, name='home'),
    path('category/<slug:slug>/', views.category, name='category'),
    path('create/', views.blog_create, name='blog_create'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    path('blog/<slug:slug>/edit/', views.blog_update, name='blog_update'),
    path('blog/<slug:slug>/delete/', views.blog_delete, name='blog_delete'),
    path('contact/', views.contact, name='contact'),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)