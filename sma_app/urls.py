from django.urls import path
from sma_app import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
]
