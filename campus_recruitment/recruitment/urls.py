from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('test/<str:test_type>/', views.take_test_view, name='take_test'),
    path('predict/', views.predict_view, name='predict'),
    path('history/', views.history_view, name='history'),
]
