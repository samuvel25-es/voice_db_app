from django.contrib import admin
from .models import CommandLog

@admin.register(CommandLog)
class CommandLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'command_text', 'created_at')
    search_fields = ('command_text', 'user__username')
    list_filter = ('created_at',)
