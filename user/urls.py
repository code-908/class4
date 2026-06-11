from django.urls import path
from .views import PostView, PostDeta, UserView, UserDeta

urlpatterns = [
    path('all/', PostView.as_view()),
    path('get/<int:id>', PostDeta.as_view()),

    path('ol/', UserView.as_view()),
    path('getol/<int:id>', UserDeta.as_view())
]