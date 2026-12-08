from django.contrib import admin
from django.contrib.auth.models import Group
from .models import Student, Teacher, Department

# Permanently remove Groups from Django Admin & Jazzmin
admin.site.unregister(Group)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'first_name', 'last_name', 'email', 'course', 'year_level')
    search_fields = ('student_id', 'first_name', 'last_name', 'email')
    list_filter = ('course', 'year_level')

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('code', 'name')
    search_fields = ('code', 'name')

    def has_module_permission(self, request):
        return False

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('teacher_id', 'first_name', 'middle_name', 'last_name', 'department', 'email')
    search_fields = ('teacher_id', 'first_name', 'last_name', 'email')
    list_filter = ('department',)