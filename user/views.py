from django.shortcuts import render
from .models import Post,User
# Create your views here.

from .serializers import PostSerializer,UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response

class PostView(APIView):
    def get(self, request,*args,**kwargs):
        post_all = Post.objects.all()
        mishka = PostSerializer(post_all, many=True)
        return Response(mishka.data)

from django.shortcuts import get_object_or_404

class PostDeta(APIView):
    def get(self, request,*args,**kwargs):       
         airpods = get_object_or_404(Post, id=kwargs['id'])
         serializer = PostSerializer(airpods)
         return Response(airpods.data)


class UserView(APIView):
    def get(self, request,*args,**kwargs):
        monitor_all = User.objects.all()
        pc = UserSerializer(monitor_all,many=True)
        return Response(pc.data)    
from django.shortcuts import get_object_or_404



class UserDeta(APIView):
    def get(self,request,*args,**kwargs):
        telefon = get_object_or_404(User, id=kwargs['id'])
        serializer = UserSerializer(telefon)
        return Response(telefon.data)
