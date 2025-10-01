from django.urls import path
from .views import create_event, default

urlpatterns = [
    path('', default, name='default'),
    path('create/<int:tier>/<str:is_package>', create_event, name='create_event'),
]