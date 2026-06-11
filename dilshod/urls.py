from django.urls import path
from .views import StudentView, StudentDeta, TeacherView, TeacherDeta

urlpatterns = [
    path('all/', StudentView.as_view()),
    path('get/<int:id>', StudentDeta.as_view()),

    path('getall/', TeacherView.as_view()),
    path('getall/<int:id>', TeacherDeta.as_view())
]