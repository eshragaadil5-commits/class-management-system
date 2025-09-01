from rest_framework import serializers
from .models  import Assignments



class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignments
        fields = '__all__'
class AssignmentSerializerCustomize(serializers.ModelSerializer):
    class Meta:
        model = Assignments
        fields = ['title','description','due_date']
