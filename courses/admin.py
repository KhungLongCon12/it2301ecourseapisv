from django.contrib import admin

# Register your models here.
from django.contrib import admin
from courses.models import Category, Course

class CourseAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'active', 'category']
    search_fields = ['subject', 'description']
    list_filter = ['id', 'subject']

admin.site.register(Category)
admin.site.register(Course, CourseAdmin)
# Register your models here.
