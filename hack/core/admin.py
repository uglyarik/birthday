from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import Group as AuthGroup

from .models import User, Group, Wish, FriendSubscription, GroupSubscription, ChatMessage


class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Дата рождения', {'fields': ('birth_date',)}),
    )


admin.site.unregister(AuthGroup)
admin.site.register(User, CustomUserAdmin)
admin.site.register(Group)
admin.site.register(Wish)
admin.site.register(FriendSubscription)
admin.site.register(GroupSubscription)
admin.site.register(ChatMessage)
