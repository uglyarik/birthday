from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('subscriptions/', views.my_subscriptions, name='my_subscriptions'),
    path('users/', views.user_list, name='user_list'),
    path('users/<int:user_id>/', views.user_detail, name='user_detail'),
    path('users/<int:user_id>/subscribe/', views.subscribe_friend, name='subscribe_friend'),
    path('users/<int:user_id>/unsubscribe/', views.unsubscribe_friend, name='unsubscribe_friend'),
    path('users/<int:user_id>/message/', views.post_message, name='post_message'),
    path('wishes/add/', views.add_wish, name='add_wish'),
    path('wishes/<int:wish_id>/delete/', views.delete_wish, name='delete_wish'),
    path('wishes/<int:wish_id>/reserve/', views.reserve_wish, name='reserve_wish'),
    path('wishes/<int:wish_id>/unreserve/', views.unreserve_wish, name='unreserve_wish'),
    path('groups/', views.group_list, name='group_list'),
    path('groups/create/', views.create_group, name='create_group'),
    path('groups/<int:group_id>/', views.group_detail, name='group_detail'),
    path('groups/<int:group_id>/join/', views.join_group, name='join_group'),
    path('groups/<int:group_id>/leave/', views.leave_group, name='leave_group'),
    path('groups/<int:group_id>/subscribe/', views.subscribe_group, name='subscribe_group'),
    path('groups/<int:group_id>/unsubscribe/', views.unsubscribe_group, name='unsubscribe_group'),
    path('clear-actions/', views.clear_actions, name='clear_actions'),
    path('offline/', views.offline, name='offline'),
    path('sw.js', views.service_worker, name='service_worker'),
]
