from django.urls import path
from .views import AssignmentListView , AssignmentRetrieveView,  AssignmentCreateView , AssignmentUpdateView , AssignmentDeleteView 





urlpatterns = [
    path('assignment/' , AssignmentListView.as_view() , name='assignment-list'),
    path('assignment/create/', AssignmentCreateView.as_view(), name='assignment-create'),
    path('assignment/<int:pk>/', AssignmentRetrieveView.as_view(), name='assignment-detail'),
    path('assignment/<int:pk>/update/', AssignmentUpdateView.as_view(), name='assignment-update'),
    path('assignment/<int:pk>/delete/', AssignmentDeleteView.as_view(), name='assignment-delete'),
]