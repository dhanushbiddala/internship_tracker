from django.contrib import admin
from .models import Status, Company, Application, Location, Position, Season, WorkMode

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ('position',)
    search_fields = ('position',)

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('city', 'state')
    search_fields = ('city', 'state')

@admin.register(Season)
class SeasonAdmin(admin.ModelAdmin):
    list_display = ('season',)

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('status',)

@admin.register(WorkMode)
class WorkModeAdmin(admin.ModelAdmin):
    list_display = ('mode',)

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'company', 'position', 'location', 'season', 'status', 'mode')
    list_filter = ('season', 'mode', 'status')
    search_fields = ('company__name', 'position__position', 'location__city', 'location__state')
    list_select_related = ('company', 'position', 'location', 'season', 'status', 'mode')
