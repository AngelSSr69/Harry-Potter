from django.contrib import admin
from django.urls import path
from app.views import *

urlpatterns = [
    path('', index_view, name='home'),
    path('<house>', house_page, name='detail'),
]