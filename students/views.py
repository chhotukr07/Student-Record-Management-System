from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Count
from django.contrib import messages
from .models import Student
import csv
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import permission_required

from django.core.validators import validate_email
from django.core.exceptions import ValidationError

@login_required(login_url='/login/')
def dashboard(request):
    total_students = Student.objects.count()

    total_courses = Student.objects.values('course').distinct().count()

    course_data = Student.objects.values('course').annotate(
        total=Count('id')
    ).order_by('-total')

    recent_students = Student.objects.order_by('-id')[:5]

    return render(request, 'dashboard.html', {
        'total_students': total_students,
        'total_courses': total_courses,
        'course_data': course_data,
        'recent_students': recent_students
    })

@login_required(login_url='/login/')
@permission_required('students.add_student', login_url='/login/', raise_exception=True)
def add_student(request):
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        if Student.objects.filter(student_id=student_id).exists():
            return render(request, 'add_student.html', {
                'error': 'This Student ID already exists!'
            })
        name = request.POST.get('name')
        email = request.POST.get('email')
        if not student_id or not name or not email:
            return render(request, 'add_student.html', {
                'error': 'Please fill all required fields!'
            })

        try:
            validate_email(email)
        except ValidationError:
            return render(request, 'add_student.html', {
                'error': 'Please enter a valid email address!'
            })
        phone = request.POST.get('phone')
        if not phone or not phone.isdigit() or len(phone) != 10:
            return render(request, 'add_student.html', {
                'error': 'Phone number must contain exactly 10 digits!'
            })
        course = request.POST.get('course')
        address = request.POST.get('address')
        if not course or not address:
            return render(request, 'add_student.html', {
                'error': 'Please fill all required fields!'
            })

        Student.objects.create(
            student_id=student_id,
            name=name,
            email=email,
            phone=phone,
            course=course,
            address=address
        )
        messages.success(request, 'Student added successfully!')
        return redirect('/')

    return render(request, 'add_student.html')



@login_required(login_url='/login/')
@permission_required('students.view_student', login_url='/login/', raise_exception=True)
def student_list(request):
    query = request.GET.get('q', '').strip()

    students = Student.objects.all().order_by('id')

    if query:
        students = students.filter(
            name__icontains=query
        ) | students.filter(
            student_id__icontains=query
        )

    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'student_list.html', {
        'students': page_obj,
        'page_obj': page_obj,
        'query': query
    })


@login_required(login_url='/login/')
@permission_required('students.change_student', login_url='/login/', raise_exception=True)
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        new_student_id = request.POST.get('student_id')
        new_name = request.POST.get('name')
        new_email = request.POST.get('email')
        new_phone = request.POST.get('phone')
        new_course = request.POST.get('course')
        new_address = request.POST.get('address')

        if not all([new_student_id, new_name, new_email, new_phone, new_course, new_address]):
            return render(request, 'edit_student.html', {
                'student': student,
                'error': 'Please fill all required fields!'
            })

        if Student.objects.filter(student_id=new_student_id).exclude(id=student.id).exists():
            return render(request, 'edit_student.html', {
                'student': student,
                'error': 'This Student ID already exists!'
            })

        student.student_id = new_student_id
        student.name = new_name

        try:
            validate_email(new_email)
        except ValidationError:
            return render(request, 'edit_student.html', {
                'student': student,
                'error': 'Please enter a valid email address!'
            })

        student.email = new_email

        if not new_phone or not new_phone.isdigit() or len(new_phone) != 10:
            return render(request, 'edit_student.html', {
                'student': student,
                'error': 'Phone number must contain exactly 10 digits!'
            })

        student.phone = new_phone
        student.course = new_course
        student.address = new_address

        student.save()
        messages.success(request, 'Student updated successfully!')
        return redirect('/students/')

    return render(request, 'edit_student.html', {
        'student': student
    })




@login_required(login_url='/login/')
@permission_required('students.delete_student', login_url='/login/', raise_exception=True)
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('/students/')

    return render(request, 'delete_student.html', {
        'student': student
    })

@login_required(login_url='/login/')
@permission_required('students.view_student', login_url='/login/', raise_exception=True)
def export_students_csv(request):
    students = Student.objects.all()

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students.csv"'

    writer = csv.writer(response)

    writer.writerow([
        'Student ID',
        'Name',
        'Email',
        'Phone',
        'Course',
        'Address'
    ])

    for student in students:
        writer.writerow([
            student.student_id,
            student.name,
            student.email,
            student.phone,
            student.course,
            student.address
        ])

    return response


@login_required(login_url='/login/')
@permission_required('students.view_student', login_url='/login/', raise_exception=True)
def student_detail(request, id):
    student = get_object_or_404(Student, id=id)

    return render(request, 'student_detail.html', {
        'student': student
    })

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('/')

        return render(request, 'login.html', {
            'error': 'Invalid username or password!'
        })

    return render(request, 'login.html')

@require_POST
def logout_view(request):
    logout(request)
    return redirect('/login/')
def logout_view(request):
    logout(request)
    return redirect('/login/')