from django.contrib import admin
from .models import Member  

# Register your models here.

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('fname', 'lname', 'email', 'contact')
    search_fields = ('fname', 'lname', 'email')
    list_filter = ('fname', 'lname')
