from django.shortcuts import render
from rest_framework.views import APIView
from . models import *
from .serializers import NoteListSerializer, NoteDetailSerializer
from rest_framework.response import Response
from rest_framework.authentication import BasicAuthentication
from rest_framework import status

# Create your views here.
class NoteListCreateAPIView(APIView):
    
    def get(self, request):
        notes = Note.objects.filter(user=request.user)
        serializer = NoteListSerializer(notes, many=True) 
        return Response(serializer.data)
    

    def post(self, request):
        many = isinstance(request.data, list)
        serializer = NoteDetailSerializer(data=request.data, many=many)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


class NoteDetailAPIView(APIView):

    def get(self, request, id):
        try:
            note = Note.objects.get(pk=id, user=request.user)
        except Note.DoesNotExist:
            return Response({"error": "Notes not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = NoteDetailSerializer(note)
        return Response(serializer.data)
    
    
    def put(self, request, id):
        try:
            note = Note.objects.get(pk=id, user=request.user)
        except Note.DoesNotExist:
            return Response({"error": "Notes not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = NoteDetailSerializer(note, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)
    

    def delete(self, request, id):
        try:
            note = Note.objects.get(pk=id, user=request.user)
        except Note.DoesNotExist:
            return Response({"error": "Notes not found"}, status=status.HTTP_404_NOT_FOUND)
        
        note.delete()
        return Response({"message": "Note deleted successfully"}, status=status.HTTP_204_NO_CONTENT)