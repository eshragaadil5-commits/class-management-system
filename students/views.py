from django.shortcuts import render
from .models import Student
from .serializers import StudentSerializer, StudentSerializerCustomize
from rest_framework import generics 
from rest_framework.permissions import IsAuthenticated


class StudentListView(generics.ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializerCustomize


class StudentCreateView(generics.CreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]


class StudentDeleteView(generics.DestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]



