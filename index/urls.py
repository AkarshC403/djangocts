from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('home/',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('services/',views.services,name='services'),
    path('contact/',views.contact,name='contact'),
    path('register/',views.register,name='register'),
    path('read/',views.read,name='read'),
    path('read1/',views.read1,name='read1'),
    path('read2/',views.read2,name='read2'),
    path('update/<int:id>/',views.update,name='update'),
    path('delete/<int:id>/',views.delete,name='delete'),
    path('signin/',views.signin,name='signin'),
    path('signup/',views.signup,name='signup'),
    ]

