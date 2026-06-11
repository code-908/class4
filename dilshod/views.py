from django.shortcuts import render
from .models import Student,Teacher
# Create your views here.

from .serializers import StudentSerializer,TeacherSerializer
from rest_framework.views import APIView
from rest_framework.response import Response

class StudentView(APIView):
    def get(self, request,*args,**kwargs):
        student_all = Student.objects.all()
        mishka = StudentSerializer(student_all, many=True)
        return Response(mishka.data)
    
from django.shortcuts import get_object_or_404

class StudentDeta(APIView):
    def get(self, request,*args,**kwargs):
        hp = get_object_or_404(Student,id=kwargs['id'])
        serializer = StudentSerializer(hp)
        return Response(hp.data)
    
class TeacherView(APIView):
    def get(self, request,arga,**kwargs):
        teacher_all = Teacher.objects.all()
        acer = TeacherSerializer(teacher_all, many=True)
        return Response(acer.data)
from django.shortcuts import get_object_or_404

class TeacherDeta(APIView):
    def get(self, request,*args,**kwargs):
        asus = get_object_or_404(Teacher, id=kwargs['id'])
        serializer = TeacherSerializer(asus)
        return ResourceWarning(asus.data)
            