from django.contrib.admin.models import LogEntry
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import RegisterForm, ProfileForm, WishForm, GroupForm, ChatMessageForm
from .models import User, Wish, Group, FriendSubscription, GroupSubscription, ChatMessage


@login_required
def dashboard(request):
    upcoming = request.user.upcoming_birthdays()
    return render(request, 'core/dashboard.html', {'upcoming': upcoming})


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
def edit_profile(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('user_detail', user_id=request.user.id)
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'core/edit_profile.html', {'form': form})


@login_required
def user_list(request):
    query = request.GET.get('q', '')
    users = User.objects.all()
    if query:
        users = users.filter(username__icontains=query)
    users = sorted(users, key=lambda u: u.days_until_birthday() if u.birth_date else 999999)
    return render(request, 'core/user_list.html', {'users': users, 'query': query})


@login_required
def user_detail(request, user_id):
    profile_user = get_object_or_404(User, id=user_id)
    wish_form = WishForm()
    chat_form = ChatMessageForm()
    chat_messages = profile_user.gift_chat.all()
    is_subscribed = request.user.friend_subscriptions.filter(friend=profile_user).exists()
    return render(request, 'core/user_detail.html', {
        'profile_user': profile_user,
        'wish_form': wish_form,
        'chat_form': chat_form,
        'chat_messages': chat_messages,
        'is_subscribed': is_subscribed,
    })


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


@login_required
def reserve_wish(request, wish_id):
    wish = get_object_or_404(Wish, id=wish_id)
    if request.method == 'POST' and wish.user != request.user and wish.reserved_by is None:
        wish.reserved_by = request.user
        wish.save()
    return redirect('user_detail', user_id=wish.user.id)


@login_required
def unreserve_wish(request, wish_id):
    wish = get_object_or_404(Wish, id=wish_id)
    if request.method == 'POST' and wish.reserved_by == request.user:
        wish.reserved_by = None
        wish.save()
    return redirect('user_detail', user_id=wish.user.id)


@login_required
def my_subscriptions(request):
    friend_subs = request.user.friend_subscriptions.all()
    group_subs = request.user.group_subscriptions.all()
    return render(request, 'core/my_subscriptions.html', {'friend_subs': friend_subs, 'group_subs': group_subs})


@login_required
def post_message(request, user_id):
    about_user = get_object_or_404(User, id=user_id)
    if request.method == 'POST' and about_user != request.user:
        form = ChatMessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.about_user = about_user
            message.author = request.user
            message.save()
    return redirect('user_detail', user_id=about_user.id)


@login_required
def subscribe_friend(request, user_id):
    friend = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        FriendSubscription.objects.get_or_create(subscriber=request.user, friend=friend)
    return redirect('user_detail', user_id=friend.id)


@login_required
def unsubscribe_friend(request, user_id):
    friend = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        FriendSubscription.objects.filter(subscriber=request.user, friend=friend).delete()
    return redirect('user_detail', user_id=friend.id)


@login_required
def group_list(request):
    groups = Group.objects.all()
    group_form = GroupForm()
    return render(request, 'core/group_list.html', {'groups': groups, 'group_form': group_form})


@login_required
def create_group(request):
    if request.method == 'POST':
        form = GroupForm(request.POST)
        if form.is_valid():
            group = form.save(commit=False)
            group.creator = request.user
            group.save()
            group.members.add(request.user)
    return redirect('group_list')


@login_required
def group_detail(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    is_subscribed = request.user.group_subscriptions.filter(group=group).exists()
    return render(request, 'core/group_detail.html', {'group': group, 'is_subscribed': is_subscribed})


@login_required
def join_group(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    if request.method == 'POST':
        group.members.add(request.user)
    return redirect('group_detail', group_id=group.id)


@login_required
def leave_group(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    if request.method == 'POST':
        group.members.remove(request.user)
    return redirect('group_detail', group_id=group.id)


@login_required
def subscribe_group(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    if request.method == 'POST':
        GroupSubscription.objects.get_or_create(subscriber=request.user, group=group)
    return redirect('group_detail', group_id=group.id)


@login_required
def unsubscribe_group(request, group_id):
    group = get_object_or_404(Group, id=group_id)
    if request.method == 'POST':
        GroupSubscription.objects.filter(subscriber=request.user, group=group).delete()
    return redirect('group_detail', group_id=group.id)


@staff_member_required
def clear_actions(request):
    if request.method == 'POST':
        LogEntry.objects.filter(user=request.user).delete()
    return redirect('admin:index')


def offline(request):
    return render(request, 'core/offline.html')


def service_worker(request):
    return render(request, 'core/sw.js', content_type='application/javascript')
