from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('course/1/')),  # редирект на курс 1
    path('', include('course.urls')),
]
