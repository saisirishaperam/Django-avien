from django.contrib import admin
from app1.models import emp
# Register your models here


class emp_admin(admin.ModelAdmin):

    list_display = ['emp_name','emp_id','emp_mob','emp_email']

admin.site.register(emp, emp_admin)


