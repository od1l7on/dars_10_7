from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Student
from .forms import StudentForm, CourseForm


def home(request):
    courses = Course.objects.all()
    students = Student.objects.all()
    context = {
        'courses': courses,
        'students': students,
    }
    return render(request, 'index.html', context)


def by_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    courses = Course.objects.all()
    students = Student.objects.filter(course=course)
    context = {
        'courses': courses,
        'students': students,
        'selected': course,
    }
    return render(request, 'index.html', context)


def detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    context = {
        'student': student,
    }
    return render(request, 'detail.html', context)


def create_student(request):
    if request.method == 'POST':
        form = StudentForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm()
    context = {
        'form': form,
    }
    return render(request, 'add_student.html', context)


def create_course(request):
    if request.method == 'POST':
        form = CourseForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CourseForm()
    context = {
        'form': form,
    }
    return render(request, 'add_course.html', context)