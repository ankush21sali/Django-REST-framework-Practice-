from django.contrib import admin
from .models import Department, Student, Faculty, Course, Enrollment

# Register your models here.
class CourseAdmin(admin.ModelAdmin):
    filter_horizontal = ('department',)


class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'date_of_birth', 'department')

admin.site.register(Course, CourseAdmin)

admin.site.register(Department)
admin.site.register(Student, StudentAdmin)
admin.site.register(Faculty)
admin.site.register(Enrollment)