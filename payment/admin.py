from django.contrib import admin
from .models import *

# Register your models here.
class MembershipFeeAdmin(admin.ModelAdmin):
    list_display = ('acknowledgement', 'name', 'membership_type', 'payment_period', 'frequency', 'recieved_date',)
    list_filter = ('membership_type',)
    search_fields = ('name',)
    ordering = ('recieved_date',)

class CoachingFeeAdmin(admin.ModelAdmin):
    list_display = ('acknowledgement', 'name', 'membership_type', 'payment_period', 'frequency', 'recieved_date',)
    list_filter = ('membership_type',)
    search_fields = ('name',)
    ordering = ('recieved_date',)

class TournamentFeeAdmin(admin.ModelAdmin):
    list_display = ('acknowledgement', 'name', 'membership_type', 'payment_period', 'frequency', 'recieved_date',)
    list_filter = ('membership_type',)
    search_fields = ('name',)
    ordering = ('recieved_date',)

class CourtRentalAdmin(admin.ModelAdmin):
    list_display = ('acknowledgement', 'name', 'membership_type', 'payment_period', 'frequency', 'recieved_date',)
    list_filter = ('membership_type',)
    search_fields = ('name',)
    ordering = ('recieved_date',)

admin.site.register(MembershipFee, MembershipFeeAdmin)
admin.site.register(CoachingFee, CoachingFeeAdmin)
admin.site.register(TournamentFee, TournamentFeeAdmin)
admin.site.register(CourtRental, CourtRentalAdmin)