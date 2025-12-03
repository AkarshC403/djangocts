from django.contrib.auth import authenticate,login
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.template.defaultfilters import first

from .models import *


def index(request):
    return render(request,'index.html')
def home(request):
    return render(request,'home.html')
def about(request):
    return render(request,'about.html')
def services(request):
    return render(request,'services.html')
def contact(request):
    return render(request,'contact.html')
def register(request):
    if request.method=="GET":
        return render(request,'register.html')
    else:
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        department=request.POST['department']
        opt=request.POST['opt']
        if opt=='student':
            Students.objects.create(firstname=firstname,lastname=lastname,department=department)
            return HttpResponse("Value Added")
        else:
            Faculty.objects.create(firstname=firstname,lastname=lastname,department=department)
            return HttpResponse("Value Added")
def read(request):
    ob=Students.objects.all()
    return render(request,'read.html',{'ob':ob})
def read1(request):
    ob=Students.objects.filter(firstname='Anju')
    return render(request,'read.html',{'ob':ob})
def read2(request):
    ob=Students.objects.get(id=4)
    return render(request,'read.html',{'ob':ob})
def update(request,id):
    if request.method=='GET':
        ob=Students.objects.get(id=id)
        return render(request,'update.html',{'ob':ob})
    elif request.method=='POST':
        firstname=request.POST['firstname']
        lastname=request.POST['lastname']
        department=request.POST['department']
        Students.objects.filter(id=id).update(firstname=firstname,lastname=lastname,department=department)

        return redirect('/read')
def delete(request,id):
    Students.objects.get(id=id).delete()
    return read(request)
def signin(request):
    if request.method == 'GET':
        return render(request, 'signin.html')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Authenticate user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return HttpResponse("User login successful")
        else:
            return HttpResponse("Invalid Username Or Password")


def signup(request):
    if request.method=='GET':
        return render(request,'signup.html')
    elif request.method=='POST':
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        User.objects.create_user(username=username,email=email,password=password)
        return HttpResponse("USER CREATED SUCCESSFULLY")
