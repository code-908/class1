from django.urls import path
from .views import UserAllView,UserDetailView,StudentAllView,StudentDetailView

urlpatterns = [
    path('all/', UserAllView.as_view()),
    path('get/<int:id>', UserDetailView.as_view()),
    

    path('ol/', StudentAllView.as_view()),
    path('mishka/<int:id>', StudentDetailView.as_view()),
]