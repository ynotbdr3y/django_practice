from django.shortcuts import render, redirect
from .models import Member
from .forms import MemberForm
from django.contrib import messages

def home(request):
  all_members = Member.objects.all
  return render(request, 'home.html', {'all' : all_members})

def join(request):
  if request.method == "POST":
    form = MemberForm(request.POST)
    if form.is_valid():
      form.save()
    else:
      fname = request.POST.get('fname')
      lname = request.POST.get('lname')
      email = request.POST.get('email')
      age = request.POST.get('age')
      passwd = request.POST.get('passwd')
      
      messages.error(request, 'Error in form submission. Please correct the errors below.')
      return render(request, 'join.html', {'fname': fname, 'lname': lname, 
                                           'email': email, 'age': age, 'passwd': passwd})
    messages.success(request, 'You have successfully joined.')
    return redirect('home')
  else:
    return render(request, 'join.html', {})