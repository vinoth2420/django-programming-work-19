from django import forms
from django_form.models import *

class TopicForm(forms.Form):
    topicname=forms.CharField()

class WebpageForm(forms.Form):
    Topicname=forms.ModelChoiceField(queryset=Topic.objects.all())
    name=forms.CharField()
    url=forms.URLField()
    email=forms.EmailField()
    