from django.shortcuts import render

from .models import Student

# Create your views here.
def student(request):

    # students = ["DK","PK","BK","AK"]

    # data = {
    #     "students": students
    # }
    students_data = Student.objects.all() # data fetching
    
    data = {
        "students_data": students_data
    }
    return render (request, "student/student.html",data)

def add_student (request):
     
     if request.method == "POST":
      #   yha hoga database me student save
          student_name = request.POST.get("input_name")
          student_email = request.POST.get("input_email")
          student_phone_number = request.POST.get("input_phone")

          Student.objects.create(
               name = student_name,
               email = student_email,
               phone_number = student_phone_number,

          )

     return render (request, "student/add_student.html")