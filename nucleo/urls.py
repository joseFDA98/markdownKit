from django.urls import path
from . import views

urlpatterns = [
    path('', views.markdown_kit_home, name='markdown_kit_home'),
]