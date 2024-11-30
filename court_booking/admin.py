from django.contrib import admin
from .models import *
# from .forms import CourtNumberAdminForm

# Register your models here.
class CourtBookingAdmin(admin.ModelAdmin):
    # form = CourtBookingForm
    def get_name(self, obj):
        if obj.parent:
            return obj.parent
        elif obj.associate:
            return obj.associate
        else:
            return "No name selected"

    get_name.short_description = 'Name'

    list_display = ('get_name', 'status', 'court_number', 'side', 'booking_date', 'time_slot',)
    list_filter = ('court_number',)
    search_fields = ('parent', 'associate',)
    # ordering = ('booking_date',)

# class MembershipTypeAdmin(admin.ModelAdmin):
#     list_display = ('name',)

# # @admin.register(CourtNumber)
# class CourtNumberAdmin(admin.ModelAdmin):
#     form = CourtNumberAdminForm

# # class CourtNumberAdmin(admin.ModelAdmin):
# #     list_display = ('number',)

# class SettingAdmin(admin.ModelAdmin):
#     list_display = ('grade', 'get_membership_types', 'get_court_numbers')
#     filter_horizontal = ('membership_types', 'court_numbers')


# admin.site.register(Setting, SettingAdmin)
admin.site.register(CourtBooking, CourtBookingAdmin)
# admin.site.register(MembershipType, MembershipTypeAdmin)
# admin.site.register(CourtNumber, CourtNumberAdmin)