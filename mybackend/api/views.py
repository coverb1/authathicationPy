from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics
from .serialisas import userSerializer
from rest_framework.permissions import IsAuthenticated,AllowAny
# Create your views here.


class createUserView(generics.CreateAPIView):
    queryset=User.objects.all() #"Get all users."
    serializer_class=userSerializer #"This view works with the User table."
    permission_classes=[AllowAny]