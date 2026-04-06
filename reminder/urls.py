from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('delete/<int:medicine_id>/', views.delete_medicine, name='delete_medicine'),
]