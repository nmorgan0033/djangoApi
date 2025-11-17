from django.urls import path
from Rest.views import post
from Rest.views import index

urlpatterns = [
    path('', index),
    path('post/', post),
]