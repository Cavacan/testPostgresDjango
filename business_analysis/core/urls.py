# core/urls.py (新規作成)
from django.urls import path
from . import views

urlpatterns = [
    path('', views.data_list, name='data_list'),
]