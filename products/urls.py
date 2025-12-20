from django.urls import path
from .views import *

urlpatterns = [
    path('', index),
    path('<int:id>/', detail),
    path('create/', accident_create, name='accident_create'),
    path('delete/<int:id>', accident_delete, name='accident_delete'),
]
