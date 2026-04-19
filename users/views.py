from django.shortcuts import render, redirect
from .forms import RegisterForm
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data['password'])
            user.save()
            return redirect('login') 
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})



def login_view(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')  
        else:
            error = "Username yoki password noto‘g‘ri!"

    return render(request, 'login.html', {'error': error})