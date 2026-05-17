from django.contrib import admin
from .models import Course, Student

admin.site.site_header = 'Kurslar'
admin.site.site_title = 'Kurslar'


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first', 'last', 'age', 'course')
    list_filter = ('course',)
    search_fields = ('first', 'last')