
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test

def superuser_login(request):
	if request.method == 'POST':
		username = request.POST.get('username')
		password = request.POST.get('password')
		user = authenticate(request, username=username, password=password)
		if user is not None and user.is_superuser:
			login(request, user)
			return redirect('/accounts/welcome/')
		else:
			messages.error(request, 'Invalid credentials or not a superuser.')
	return render(request, 'accounts/login.html')

from django.contrib.auth.decorators import login_required

@login_required(login_url='/accounts/login/')
def welcome(request):
	return render(request, 'accounts/welcome.html')
