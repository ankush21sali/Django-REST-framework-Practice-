from rest_framework.authtoken.views import obtain_auth_token
from django.urls import path
from .views import StudentView, department, faculty, course, enrollment

urlpatterns = [
    path('api/token/', obtain_auth_token),

    path('api/department/', department),
    path('api/department/<int:id>/', department),

    path('api/student/', StudentView.as_view()),
    path('api/student/<int:id>/', StudentView.as_view()),

    path('api/faculty/', faculty),
    path('api/faculty/<int:id>/', faculty),

    path('api/course/', course),
    path('api/course/<int:id>/', course),

    path('api/enrollment/', enrollment),
    path('api/enrollment/<int:id>/', enrollment),
]
