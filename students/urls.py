from django.urls import path
from .views import *



urlpatterns = [
    path('students/' , StudentListView.as_view() , name='student-list'),
    path('students/create/', StudentCreateView.as_view(), name='student-create'),
    path('students/<int:pk>/delete/', StudentDeleteView.as_view(), name='student-delete'),
]