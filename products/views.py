from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def index(request):
    return HttpResponse('Hello world')
    

def new_products(request):
    return HttpResponse('New Product Page')
