from django.contrib import admin

# Register your models here.

from django_form.models import *

admin.site.register(Topic)
admin.site.register(Webpage)
admin.site.register(AccessRecord)

