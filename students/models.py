
from datetime import date
from django.db import models


class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, null=True, blank=True)
    course = models.CharField(max_length=100)
    year_level = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Department(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.code} - {self.name}"


class Teacher(models.Model):
    teacher_id = models.CharField(max_length=20, unique=True, blank=True)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    last_name = models.CharField(max_length=100)
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT
    )
    email = models.EmailField(max_length=100, unique=True)

    @classmethod
    def generate_next_id(cls):
        year_prefix = date.today().strftime('%y')
        prefix = f"{year_prefix}-TC-"

        last_teacher = cls.objects.filter(
            teacher_id__startswith=prefix
        ).order_by('-teacher_id').first()

        if last_teacher:
            last_num = int(last_teacher.teacher_id.split('-')[-1])
            next_num = last_num + 1
        else:
            next_num = 1

        return f"{prefix}{next_num:04d}"

    def save(self, *args, **kwargs):
        # Automatically generate Teacher ID
        if not self.teacher_id:
            self.teacher_id = self.generate_next_id()

        # Convert empty or whitespace-only middle name to NULL
        if not self.middle_name or not self.middle_name.strip():
            self.middle_name = None

        super().save(*args, **kwargs)

    @property
    def middle_name_display(self):
        # Display NULL when middle name is empty
        return self.middle_name if self.middle_name else "NULL"

    def __str__(self):
        return f"{self.teacher_id} - {self.last_name}, {self.first_name}"
