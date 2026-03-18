
from django.urls import path
from . import views
app_name="students"
urlpatterns = [
 path("student/",views.student,name="student"),
 path("add-student/", views.add_student,name="add_student"),
]
