from django.urls import path, include
from dj_login_app.views import index
urlpatterns = [
    path('', index),
]