from django.shortcuts import render
from .models import Professor
from .serializers import ProfessorSerializer, ProfessorSerializerCustomize
from rest_framework import generics 
from rest_framework.permissions import IsAuthenticated


class ProfessorsListView(generics.ListAPIView):
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializerCustomize


class ProfessorsCreateView(generics.CreateAPIView):
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializer
    permission_classes = [IsAuthenticated]


class ProfessorsDeleteView(generics.DestroyAPIView):
    queryset = Professor.objects.all()
    serializer_class = ProfessorSerializer
    permission_classes = [IsAuthenticated]

