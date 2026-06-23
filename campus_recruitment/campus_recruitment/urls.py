"""campus_recruitment URL Configuration"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', include('recruitment.urls')),
    path('home/', RedirectView.as_view(url='/', permanent=False)),
]
