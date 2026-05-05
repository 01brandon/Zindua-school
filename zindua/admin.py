from django.contrib import admin
from .models import Programme, TeamMember


# registering with @admin.register decorator - copilot showed me this cleaner way!
@admin.register(Programme)
class ProgrammeAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'duration', 'is_active']
    list_filter = ['level', 'is_active']
    search_fields = ['name', 'description']


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'role']
    search_fields = ['name', 'role']
