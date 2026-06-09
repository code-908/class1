from django.shortcuts import render
from .models import User,Student
# Create your views here.
from .serializers import UserSerializer,StudentSerializer
from rest_framework.views import APIView
from rest_framework.response import Response


class UserAllView(APIView):
    def get(self, request,*args,**kwargs):
        user_all = User.objects.all()
        dilshod = UserSerializer(user_all,many=True)
        return Response(dilshod.data)
from django.shortcuts import get_object_or_404

class UserDetailView(APIView):
    def get(self, request, *args, **kwargs):
        user = get_object_or_404(User, id=kwargs['id'])
        serializer = UserSerializer(user)
        return Response(serializer.data) 
    
class StudentAllView(APIView):
    def get(self, request,*args,**kwargs):
        Student_all = Student.objects.all()
        dastan = StudentSerializer(Student_all,many=True)
        return Response(dastan.data)    
from django.shortcuts import get_object_or_404    

class StudentDetailView(APIView):
    def get(self, request, *args, **kwargs):
        student = get_object_or_404(Student, id=kwargs['id'])
        serializer = StudentSerializer(student)
        return Response(serializer.data)
