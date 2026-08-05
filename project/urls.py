"""
URL configuration for project project.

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
from django.urls import path,include
from app.views import *
from rest_framework.routers import DefaultRouter    
from app.routers import router
urlpatterns = [
    path('admin/', admin.site.urls),
    # funtion based views url
    # path('student_list/', student_list, name='student_list'),
    # path('stu_detail/<int:pk>/', stu_detail, name='stu_detail'),

    # class based views url
    # path("student_list/", student_list.as_view()),
    # path("stu_detail/<int:pk>/", stu_detail.as_view()),

    # Mixing Based Views 
    # path("student_list/", student_list.as_view()),
    # path("stu_detail/<int:pk>/", stu_detail.as_view()),

    # generic class-based views url
    # path("student_list/", student_list.as_view()),
    # path("stu_detail/<int:pk>/", stu_detail.as_view()),

    # ViewSet class based views
    path('', include(router.urls)),

]

