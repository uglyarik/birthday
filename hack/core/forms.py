from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User, Wish, Group, ChatMessage


class RegisterForm(UserCreationForm):
    birth_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = User
        fields = ['username', 'birth_date']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields.pop('usable_password', None)


class ProfileForm(forms.ModelForm):
    birth_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), required=False)

    class Meta:
        model = User
        fields = ['username', 'birth_date']


class WishForm(forms.ModelForm):
    class Meta:
        model = Wish
        fields = ['title', 'description', 'link']


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name']


class ChatMessageForm(forms.ModelForm):
    class Meta:
        model = ChatMessage
        fields = ['text']
