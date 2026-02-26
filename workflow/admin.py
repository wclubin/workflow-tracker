from django.contrib import admin
from .models import Request, RequestDecision


@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "status", "created_by", "reviewed_by", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("title", "description", "created_by__username", "created_by__email")


@admin.register(RequestDecision)
class RequestDecisionAdmin(admin.ModelAdmin):
    list_display = ("id", "request", "action", "actor", "timestamp")
    list_filter = ("action", "timestamp")
    search_fields = ("request__title", "actor__username", "actor__email", "comment")
