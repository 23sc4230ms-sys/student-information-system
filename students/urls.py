
from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [

    path('', views.student_list, name='home'),


    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_create, name='student_create'),
    path('students/edit/<int:id>/', views.student_update, name='student_update'),
    path('students/delete/<int:id>/', views.student_delete, name='student_delete'),


    path('teachers/', views.teacher_list, name='teacher_list'),
    path('teachers/add/', views.teacher_create, name='teacher_create'),
    path('teachers/edit/<int:id>/', views.teacher_update, name='teacher_update'),
    path('teachers/delete/<int:id>/', views.teacher_delete, name='teacher_delete'),


    path('departments/add/', views.department_create, name='department_create'),
]
