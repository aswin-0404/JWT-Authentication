from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import Regisgterserializer,Loginserializer
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class Registerview(APIView):
    def post(self,request):
        serializer=Regisgterserializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message":"registration successfull"},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class Loginview(APIView):
    def post(self,request):
        serializer=Loginserializer(data=request.data)

        if serializer.is_valid():
            username=serializer.validated_data['username']
            password=serializer.validated_data['password']

            user=authenticate(username=username,password=password)

            if user:
                return Response({"message":"Login Successfull","welcome":f"welcome {username}!"},status=status.HTTP_200_OK)
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)
    
class Autehnticatedapiview(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        return Response({"message":"yah your authentication success!"})

