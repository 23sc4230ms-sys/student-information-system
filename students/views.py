from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Student, Teacher, Department


def about(request):
    return HttpResponse("This is the About Page.")


# --- STUDENT CRUD ---

def student_list(request):
    students = Student.objects.all().order_by('id')
    return render(request, 'student_list.html', {'students': students})


def student_create(request):
    if request.method == "POST":
        Student.objects.create(
            student_id=request.POST.get('student_id'),
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            course=request.POST.get('course'),
            year_level=request.POST.get('year_level'),
        )
        return redirect('student_list')

    return render(request, 'student_form.html')


def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.student_id = request.POST.get('student_id')
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.email = request.POST.get('email')
        student.course = request.POST.get('course')
        student.year_level = request.POST.get('year_level')
        student.save()
        return redirect('student_list')

    return render(request, 'student_form.html', {'student': student})


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect('student_list')

    return render(request, 'student_confirm.html', {'student': student})


# --- TEACHER CRUD ---

def teacher_list(request):
    teachers = Teacher.objects.all().order_by('id')
    return render(request, 'teacher_list.html', {'teachers': teachers})


def teacher_create(request):
    departments = Department.objects.all().order_by('code')
    next_teacher_id = Teacher.generate_next_id()

    if request.method == "POST":
        dept_id = request.POST.get('department')
        Teacher.objects.create(
            teacher_id=request.POST.get('teacher_id') or next_teacher_id,
            first_name=request.POST.get('first_name'),
            middle_name=request.POST.get('middle_name') or None,
            last_name=request.POST.get('last_name'),
            department_id=dept_id if dept_id else None,
            email=request.POST.get('email'),
        )
        return redirect('teacher_list')

    return render(request, 'teacher_form.html', {
        'departments': departments,
        'next_teacher_id': next_teacher_id,
    })


def teacher_update(request, id):
    teacher = get_object_or_404(Teacher, id=id)
    departments = Department.objects.all().order_by('code')

    if request.method == "POST":
        dept_id = request.POST.get('department')
        if request.POST.get('teacher_id'):
            teacher.teacher_id = request.POST.get('teacher_id')
        teacher.first_name = request.POST.get('first_name')
        teacher.middle_name = request.POST.get('middle_name') or None
        teacher.last_name = request.POST.get('last_name')
        teacher.department_id = dept_id if dept_id else None
        teacher.email = request.POST.get('email')
        teacher.save()
        return redirect('teacher_list')

    return render(request, 'teacher_form.html', {
        'teacher': teacher,
        'departments': departments,
        'next_teacher_id': teacher.teacher_id,
    })


def teacher_delete(request, id):
    teacher = get_object_or_404(Teacher, id=id)

    if request.method == "POST":
        teacher.delete()
        return redirect('teacher_list')

    return render(request, 'teacher_confirm.html', {'teacher': teacher})


# --- QUICK ADD DEPARTMENT ---

def department_create(request):
    if request.method == "POST":
        code = request.POST.get('code', '').strip().upper()
        name = request.POST.get('name', '').strip()
        if code and name:
            Department.objects.create(code=code, name=name)
        return redirect('teacher_create')

    return render(request, 'department_form.html')