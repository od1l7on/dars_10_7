from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('course/<int:course_id>/', views.by_course, name='by_course'),
    path('student/<int:student_id>/', views.detail, name='detail'),
    path('student/add/', views.create_student, name='create_student'),
    path('course/add/', views.create_course, name='create_course'),
]