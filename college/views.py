from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import BasicAuthentication
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *

# Create your views here.

@api_view(['GET'])
def department(request, id=None):
    if id:
        try:
            department = Department.objects.get(pk=id)
            serializer = DepartmentSerializer(department)
        except Department.DoesNotExist:
            return Response({"error": "Department not found"}, status=404)
    else:
        departments = Department.objects.all()
        serializer = DepartmentSerializer(departments, many=True) 

    return Response(serializer.data)




@api_view(['GET', 'POST'])
def faculty(request, id=None):
    if request.method == 'GET':
        if id:
            try:
                faculty = Faculty.objects.get(pk=id)
                serializer = FacultySerializer(faculty)
            except Faculty.DoesNotExist:
                return Response({"error": "Faculty not found"}, status=404)
        else:
            faculties = Faculty.objects.all()
            serializer = FacultySerializer(faculties, many=True)
            
        return Response(serializer.data)
    
    if request.method == 'POST':
        many = isinstance(request.data, list)
        serializer = FacultySerializer(data=request.data, many=many)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET', 'POST'])
def course(request, id=None):
    if request.method == 'GET':
        if id:
            try:
                course = Course.objects.get(pk=id)
                serializer = CourseSerializer(course)
            except Course.DoesNotExist:
                return Response({"error": "Course not found"}, status=404)
        else:
            courses = Course.objects.all()
            serializer = CourseSerializer(courses, many=True)

        return Response(serializer.data)
    


@api_view(['GET', 'POST'])
def enrollment(request, id=None):
    if request.method == 'GET':
        if id:
            try:
                enrollments = Enrollment.objects.get(pk=id)
                serializer = EnrollmentSerializer(enrollments)
            except Enrollment.DoesNotExist:
                return Response({"error": "Enrollment not found"}, status=404)
        else:
            enrollment = Enrollment.objects.all()
            serializer = EnrollmentSerializer(enrollment, many=True)
            
        return Response(serializer.data)
    
    if request.method == 'POST':
        many = isinstance(request.data, list)
        serializer = EnrollmentSerializer(data=request.data, many=many)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


class StudentView(APIView):

    def get(self, request, id=None):
        if id:
            try:
                student = Student.objects.get(pk=id)
                serializer = StudentSerializer(student)
            except Student.DoesNotExist:
                return Response({"error": "Student not found"}, status=404)
            
        else:
            students = Student.objects.all()
            serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)
    
    
    def post(self, request):
        many = isinstance(request.data, list)
        serializer = StudentSerializer(data=request.data, many=many)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def put(self, request, id=None):
        if not id:
             return Response({"error": "ID is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            student = Student.objects.get(pk=id)
        except Student.DoesNotExist:
            return Response({"error": "Student not found"}, status=404)
        
        serializer = StudentSerializer(student, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    def patch(self, request, id=None):
        if not id:
            return Response({"error": "ID is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            student = Student.objects.get(pk=id)
        except Student.DoesNotExist:
            return Response({"error": "Student not found"}, status=404)
        
        serializer = StudentSerializer(student, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, id=None):
        if not id:
            return Response({"error": "ID is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            student = Student.objects.get(pk=id)
        except Student.DoesNotExist:
            return Response({"error": "Student not found"}, status=404)
        
        student.delete()
        return Response({"message": "Student deleted successfully"}, status=204)