from rest_framework import serializers
from .models import *

class NoteListSerializer(serializers.ModelSerializer):

    class Meta:
        model = Note
        fields = ['id', 'title', 'created_at', 'updated_at']


class NoteDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = Note
        fields = ['id', 'title', 'content', 'created_at', 'updated_at']