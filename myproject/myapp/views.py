from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect

from .models import Member

# Create your views here.
def home(request):
    members = Member.objects.all()
    return render(request, 'home.html', {'members': members})


def about(request):
    return HttpResponse("This is the about page.")


def add(request):
    if request.method == 'POST':
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        Member.objects.create(fname=fname, lname=lname, email=email, contact=contact)
        return redirect('home')
    return render(request, 'add.html')


def update(request, id):
    member = get_object_or_404(Member, id=id)
    if request.method == 'POST':
        member.fname = request.POST.get('fname', member.fname)
        member.lname = request.POST.get('lname', member.lname)
        member.email = request.POST.get('email', member.email)
        member.contact = request.POST.get('contact', member.contact)
        member.save()
        return redirect('home')
    return render(request, 'update.html', {'member': member})


def delete(request, id):
    member = get_object_or_404(Member, id=id)
    if request.method == 'POST':
        member.delete()
        return redirect('home')
    return render(request, 'delete.html', {'member': member})