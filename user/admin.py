from django.contrib import admin
from .models import User,Student
# Register your models here.

class UserAdmin(admin.ModelAdmin):
    list_display = ('name', 'surname', 'age',)

class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'age')   


admin.site.register(User, UserAdmin)    
admin.site.register(Student,StudentAdmin)