from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.username


class Group(models.Model):
    name = models.CharField(max_length=100)
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_groups')
    members = models.ManyToManyField(User, related_name='member_groups')

    def __str__(self):
        return self.name


class Wish(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishes')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title


class FriendSubscription(models.Model):
    subscriber = models.ForeignKey(User, on_delete=models.CASCADE, related_name='friend_subscriptions')
    friend = models.ForeignKey(User, on_delete=models.CASCADE, related_name='friend_subscribers')

    def __str__(self):
        return f'{self.subscriber} -> {self.friend}'


class GroupSubscription(models.Model):
    subscriber = models.ForeignKey(User, on_delete=models.CASCADE, related_name='group_subscriptions')
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='subscribers')

    def __str__(self):
        return f'{self.subscriber} -> {self.group}'


class ChatMessage(models.Model):
    about_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='gift_chat')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='authored_messages')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'{self.author}: {self.text[:20]}'
