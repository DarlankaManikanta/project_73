from django.contrib import admin

# Register your models here.

from app1.models import Student

class Student_Admin(admin.ModelAdmin):

    list_display = ['student_name','student_id','student_age','student_email']
    search_fields = ['student_name','student_id']

admin.site.register(Student,Student_Admin)