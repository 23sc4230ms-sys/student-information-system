from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
]

# Custom Admin Branding
admin.site.site_header = "Student Information System Admin"
admin.site.site_title = "SIS Admin Portal"
admin.site.index_title = "Welcome to the Student Management Dashboard"