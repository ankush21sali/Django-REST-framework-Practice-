from django.urls import path
from .views import NoteListCreateAPIView, NoteDetailAPIView

urlpatterns = [
    path("api/notes/", NoteListCreateAPIView.as_view()),
    path("api/notes/<int:id>/", NoteDetailAPIView.as_view()),
]
