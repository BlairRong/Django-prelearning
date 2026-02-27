from django.shortcuts import render
from django.http import HttpResponse    #new add 

def home(request):                       #new add  create a blog home page
    return HttpResponse('<h1>Blog Home</h1>')

def about(request):                       #new add create a blog about page
    return HttpResponse('<h1>Blog About</h1>')