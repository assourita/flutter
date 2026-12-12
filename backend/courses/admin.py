from django.contrib import admin

from .models import Course, Module


class ModuleInline(admin.TabularInline):
    model = Module
    extra = 0


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "level", "status", "updated_at")
    list_filter = ("level", "status")
    search_fields = ("title",)
    inlines = [ModuleInline]


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ("order", "title", "course", "level")
    list_filter = ("level", "course")
    ordering = ("order",)
