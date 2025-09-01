from django.urls import path
from .views import ProfessorsListView , ProfessorsCreateView , ProfessorsDeleteView





urlpatterns = [
    path('professors/' , ProfessorsListView.as_view() , name='professor-list'),
    path('professors/create/', ProfessorsCreateView.as_view(), name='professor-create'),
    path('professors/<int:pk>/delete/', ProfessorsDeleteView.as_view(), name='professor-delete'),
]