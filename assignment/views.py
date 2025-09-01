from django.shortcuts import render
from .models import Assignments
from .serializers import AssignmentSerializer, AssignmentSerializerCustomize
from rest_framework import generics 
from rest_framework.permissions import IsAuthenticated



class AssignmentListView(generics.ListAPIView):
    queryset = Assignments.objects.all()
    serializer_class = AssignmentSerializerCustomize
   


class AssignmentCreateView(generics.ListCreateAPIView):
    queryset = Assignments.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [IsAuthenticated]

class AssignmentRetrieveView(generics.RetrieveAPIView):
    queryset = Assignments.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [IsAuthenticated]

class AssignmentUpdateView(generics.UpdateAPIView):
    queryset = Assignments.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [IsAuthenticated]

class AssignmentDeleteView(generics.DestroyAPIView):
    queryset = Assignments.objects.all()
    serializer_class = AssignmentSerializer
    permission_classes = [IsAuthenticated]
