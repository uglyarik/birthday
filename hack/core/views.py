from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import RegisterForm, WishForm
from .models import User, Wish


def dashboard(request):
    return render(request, 'core/dashboard.html')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def user_list(request):
    users = User.objects.all()
    return render(request, 'core/user_list.html', {'users': users})


@login_required
def user_detail(request, user_id):
    profile_user = get_object_or_404(User, id=user_id)
    wish_form = WishForm()
    return render(request, 'core/user_detail.html', {'profile_user': profile_user, 'wish_form': wish_form})


@login_required
def add_wish(request):
    if request.method == 'POST':
        form = WishForm(request.POST)
        if form.is_valid():
            wish = form.save(commit=False)
            wish.user = request.user
            wish.save()
    return redirect('user_detail', user_id=request.user.id)


@login_required
def delete_wish(request, wish_id):
    wish = get_object_or_404(Wish, id=wish_id)
    if wish.user == request.user:
        wish.delete()
    return redirect('user_detail', user_id=request.user.id)
