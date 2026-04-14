from django.db import models

# Create your models here.
GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    )


class Student(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    date_of_birth = models.DateField(help_text="Format: YYYY-MM-DD", blank=False)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    department = models.ForeignKey('Department', on_delete=models.CASCADE, related_name='students')

    def __str__(self):
        return self.name
    

class Faculty(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    department = models.ForeignKey('Department', on_delete=models.CASCADE, related_name='faculties')

    def __str__(self):
        return self.name
    
    
class Department(models.Model):
    name = models.CharField(max_length=100)
    hod = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True, blank=True, related_name='headed_departments')

    def __str__(self):
        return self.name
    

class Course(models.Model):
    name = models.CharField(max_length=100)
    department = models.ManyToManyField(Department, related_name='courses')
    fees = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.PositiveIntegerField(help_text="Duration in months")

    def __str__(self):
        return self.name
    

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enroll_date = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f'{self.student.name} - {self.course.name}'
    