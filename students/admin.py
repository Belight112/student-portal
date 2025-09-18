# students/admin.py
from django.contrib import admin
from .models import StudentProfile, Assignment, Announcement, CourseMaterial


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
        list_display = ('full_name', 'department', 'matric_number', 'role')  # ✅ FIXED



@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'student', 'uploaded_at')


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')


@admin.register(CourseMaterial)
class CourseMaterialAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at')
from .models import Result

admin.site.register(Result)
