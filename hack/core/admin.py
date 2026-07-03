from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Group, Wish, FriendSubscription, GroupSubscription, ChatMessage

admin.site.register(User, UserAdmin)
admin.site.register(Group)
admin.site.register(Wish)
admin.site.register(FriendSubscription)
admin.site.register(GroupSubscription)
admin.site.register(ChatMessage)
