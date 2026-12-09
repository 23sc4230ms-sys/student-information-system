
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group

from .models import Student, Teacher, Department


# Remove Users and Groups from Django Admin
User = get_user_model()

try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

try:
    admin.site.unregister(Group)
except admin.sites.NotRegistered:
    pass


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'student_id',
        'first_name',
        'last_name',
        'email',
        'course',
        'year_level'
    )

    search_fields = (
        'student_id',
        'first_name',
        'last_name',
        'email'
    )

    list_filter = ('course', 'year_level')

    # Display NULL for empty fields
    empty_value_display = 'NULL'


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('code', 'name')
    search_fields = ('code', 'name')

    def has_module_permission(self, request):
        return False


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        'teacher_id',
        'first_name',
        'middle_name',
        'last_name',
        'department_display',
        'email'
    )

    search_fields = (
        'teacher_id',
        'first_name',
        'last_name',
        'email'
    )

    list_filter = ('department',)

    # Display NULL for empty fields
    empty_value_display = 'NULL'

    @admin.display(description='Department', empty_value='NULL')
    def department_display(self, obj):
        if obj.department is None:
            return None
        return obj.department
