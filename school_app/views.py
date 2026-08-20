from django.shortcuts import render
from django.http import HttpResponse
from .models import *
# Create your views here.

def links(request):
    return HttpResponse("""
    <a href="http://127.0.0.1:8000/">display</a>
    <a href="http://127.0.0.1:8000/insert/">insert</a>
    <a href="http://127.0.0.1:8000/update/">display</a>
    
    """)


def display(request):
    show = student.objects.all().values()
    return render( request , 'display.html' , {'shows' : show} )



def insert(request):
    if request.method == "POST":
        no = request.POST.get('mynum')
        first = request.POST.get('fname')
        last = request.POST.get('lname')

        obj = student( sr_no = no , firstname = first , lastname = last)
        obj.save()
        show = student.objects.all().values()
        return render( request , 'display.html' , {'shows' : show} )
    return render( request , 'insert.html')


def delete(request , id):
    show = student.objects.get(id=id)
    show.delete()
    show = student.objects.all().values()
    return render( request , 'display.html' , {'shows' : show} )

def update(request , id):
    show = student.objects.get(id=id)
    if request.method == "POST":
        show.sr_no = request.POST.get('mynum')
        show.firstname = request.POST.get('fname')
        show.lastname = request.POST.get('lname')
        show.save()
        show = student.objects.all().values()
        return render( request , 'display.html' , {'shows' : show} )
    return render( request , 'update.html' ,  {'upd' : show})


