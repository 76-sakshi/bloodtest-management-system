from django.shortcuts import render , redirect
from .models import Appointment
from django.contrib import messages
from .models import Register
from .models import Report
def index(request):
    return render(request , 'index.html')

def appointment(request):
    if request.method == "POST":
        Appointment.objects.create(
            patient_name=request.POST['name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            test_type=request.POST['test_type'],
            appointment_date=request.POST['appointment_date'],
            appointment_time=request.POST['appointment_time'],
            notes=request.POST['notes']
        )

        return redirect('/')

    return render(request, 'appointment.html')
        
def report(request):
    user_id = request.session.get('user_id')

    reports = Report.objects.filter(
        patient_id=user_id
    )

    return render(
        request,
        'report.html',
        {'reports': reports}
    )
def logout(request):
    request.session.flush()
    return redirect('home')
def login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = Register.objects.filter(
            username=username,
            password1 =password
        ).first()

        if user:
            request.session['user_id'] = user.id
            request.session['username'] = user.username
            
            return redirect('home')  
    
        else:
            return render(
                request,
                'login.html',
                {'error':'invalid username or password'}

            )
    return render(request,'login.html')
    

def register(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        username= request.POST.get("username")
        email = request.POST.get("email")
        phone= request.POST.get("phone")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        Register.objects.create(
        fullname = fullname,
        username =username,
        email = email,
        phone = phone,
        password1 = password1,
        password2 = password2
        )
        messages.success(request, "Successfully Registered!")
        return redirect('home')  
    return render(request , "register.html")

def view_appointments(request):
    appointments = Appointment.objects.all()

    return render(
        request,
        'view_appointments.html',
        {'appointments': appointments}
    )