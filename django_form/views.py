from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django_form.models import *
from django_form.forms import *

def insert_topic(request):
    EDFTO=TopicForm()
    d={'EDFTO':EDFTO}
    if request.method == 'POST':
        DFTO=TopicForm(request.POST)
        if DFTO.is_valid():
            topicname=DFTO.cleaned_data['topicname']
            TTO=Topic.objects.get_or_create(topic_name=topicname)
            if TTO[1]:
                return HttpResponse('Topic Is Created')
            else:
                return HttpResponse('Topic Is Already Present')
        else:
            return HttpResponse('Invalid Data')


    return render(request,'insert_topic.html',d)

def insert_webpage(request):
    EDFWO=WebpageForm()
    d={'EDFWO':EDFWO}
    if request.method == 'POST':
        DFWO=WebpageForm(request.POST)
        if DFWO.is_valid():
            topicname=DFWO.cleaned_data['topicname']
            name=DFWO.cleaned_data['name']
            url=DFWO.cleaned_data['url']
            email=DFWO.cleaned_data['email']

            TWO=Webpage.objects.get_or_create(topic_name=topicname,name=name,url=url,email=email)
    
    return render(request,'insert_webpage.html',d)