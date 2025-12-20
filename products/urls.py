from django.urls import path
from products import views

urlpatterns = [
    path('', views.index, name = 'index'),
    path('<int:id>/', views.detail),
    path('create/', views.accident_create, name='accident_create'),
    path('delete/<int:id>', views.accident_delete, name='accident_delete'),
]
