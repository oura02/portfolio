# contact/admin.py
from django.contrib import admin
from .models import Message


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['nom', 'email', 'sujet', 'lu', 'date_envoi']
    list_editable = ['lu']
    list_filter = ['lu']
    readonly_fields = ['nom', 'email', 'sujet', 'message', 'date_envoi']