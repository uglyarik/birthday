import datetime

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.username

    def days_until_birthday(self):
        today = datetime.date.today()
        year = today.year
        try:
            birthday = self.birth_date.replace(year=year)
        except ValueError:
            birthday = datetime.date(year, 2, 28)
        if birthday < today:
            try:
                birthday = self.birth_date.replace(year=year + 1)
            except ValueError:
                birthday = datetime.date(year + 1, 2, 28)
        return (birthday - today).days

    def upcoming_birthdays(self):
        people = set()
        for sub in self.friend_subscriptions.all():
            people.add(sub.friend)
        for sub in self.group_subscriptions.all():
            for member in sub.group.members.all():
                people.add(member)
        people.discard(self)

        result = []
        for person in people:
            if person.birth_date:
                days = person.days_until_birthday()
                if days <= 30:
                    result.append({'user': person, 'days': days})
        result.sort(key=lambda item: item['days'])
        return result


class Group(models.Model):
    name = models.CharField(max_length=100)
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_groups')
    members = models.ManyToManyField(User, related_name='member_groups')

    class Meta:
        verbose_name = 'группа'
        verbose_name_plural = 'группы'

    def __str__(self):
        return self.name


class Wish(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishes')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    link = models.URLField(blank=True)
    reserved_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='reserved_wishes')

    class Meta:
        verbose_name = 'подарок'
        verbose_name_plural = 'подарки'

    def __str__(self):
        return self.title


class FriendSubscription(models.Model):
    subscriber = models.ForeignKey(User, on_delete=models.CASCADE, related_name='friend_subscriptions')
    friend = models.ForeignKey(User, on_delete=models.CASCADE, related_name='friend_subscribers')

    class Meta:
        verbose_name = 'подписка на друга'
        verbose_name_plural = 'подписки на друзей'

    def __str__(self):
        return f'{self.subscriber} -> {self.friend}'


class GroupSubscription(models.Model):
    subscriber = models.ForeignKey(User, on_delete=models.CASCADE, related_name='group_subscriptions')
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='subscribers')

    class Meta:
        verbose_name = 'подписка на группу'
        verbose_name_plural = 'подписки на группы'

    def __str__(self):
        return f'{self.subscriber} -> {self.group}'


class ChatMessage(models.Model):
    about_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='gift_chat')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='authored_messages')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'сообщение чата'
        verbose_name_plural = 'сообщения чата'

    def __str__(self):
        return f'{self.author}: {self.text[:20]}'
