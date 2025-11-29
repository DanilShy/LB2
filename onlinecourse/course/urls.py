from django.urls import path
from . import views

app_name = 'onlinecourse'

urlpatterns = [
    path('', views.index, name='home'),
    path('course/<int:course_id>/', views.course_detail, name='course_detail'),
    path('course/<int:course_id>/submit/', views.submit, name='submit'),
    path('course/<int:course_id>/submission/<int:submission_id>/result/', views.show_exam_result, name='exam_result'),
    path('course/<int:course_id>/exam/', views.exam, name='exam'),
]
