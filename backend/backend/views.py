from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User,Job,Application
from django.shortcuts import render
from django.http import JsonResponse

@api_view(['GET'])

def hello_api(request):
    return Response({'message':'hello from django API'})

def user_list(request):
    if request.method == "POST":
        print(request.POST)
    
    