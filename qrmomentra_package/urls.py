from django.urls import path
from .views import package

urlpatterns = [
    path('', package, name='package'),
]