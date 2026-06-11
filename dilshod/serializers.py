from rest_framework import serializers
from .models import Student,Teacher

class StudentSerializer(serializers.Serializer):
    name = serializers.CharField()
    age = serializers.IntegerField()

class TeacherSerializer(serializers.Serializer):
    surname = serializers.CharField()
    username = serializers.CharField()
