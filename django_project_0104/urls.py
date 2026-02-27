"""
URL configuration for django_project_0104 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include  #inport a include function

urlpatterns = [
    path('admin/', admin.site.urls),
    path('blog/', include('blog.urls')),  #new add 
]
#if in the future test website before launch can change the blog name, 
#like: path('blog_dev/', include('blog.urls')), 
#go the webpage type localhost:8000/blog_dev/about/

#if we want to make blog as home page, see the home page as blog page
#path('', include('blog.urls')), 