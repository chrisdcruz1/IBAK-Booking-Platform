from django.contrib import admin
from .models import *
from .forms import *

# Register your models here.
class MembershipTypeAdmin(admin.ModelAdmin):
    list_display = ('name',)

class CourtNumberAdmin(admin.ModelAdmin):
    list_display = ('number',)

class SettingAdmin(admin.ModelAdmin):
    list_display = ('grade', 'get_membership_types', 'get_court_numbers')
    filter_horizontal = ('membership_types', 'court_numbers')

class BookingRestrictionAdmin(admin.ModelAdmin):
    list_display = ('start_time', 'end_time', 'get_restricted_days_display')


admin.site.register(Setting, SettingAdmin)
admin.site.register(MembershipType, MembershipTypeAdmin)
admin.site.register(CourtNumber, CourtNumberAdmin)
admin.site.register(BookingRestriction, BookingRestrictionAdmin)