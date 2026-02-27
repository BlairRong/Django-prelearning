from django.urls import path
from . import views   #new add

urlpatterns = [
    path('', views.home, name='blog-home'),          #new add
    path('about/', views.about, name='blog-about'),   #new add
] 

#change the content from project urls.py
