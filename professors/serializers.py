from rest_framework import serializers  
from .models  import Professor

class ProfessorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Professor
        fields = '__all__'
class ProfessorSerializerCustomize(serializers.ModelSerializer):
    class Meta:
        model = Professor
        fields = ['name', 'email', 'assigned_courses']