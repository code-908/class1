from rest_framework import serializers
from .models import User,Student

class UserSerializer(serializers.Serializer):
    name = serializers.CharField()
    surname = serializers.CharField()
    age = serializers.IntegerField()

class StudentSerializer(serializers.Serializer):
    username = serializers.CharField()
    age = serializers.IntegerField()    