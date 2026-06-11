from rest_framework import serializers
from .models import Post,User

class PostSerializer(serializers.Serializer):
     title = serializers.CharField()
     bio = serializers.CharField()  

class UserSerializer(serializers.Serializer):
         name = serializers.CharField()
         surname = serializers.CharField()
         age = serializers.IntegerField()    