from django.contrib import admin
from registration.models import *
from memberships.models import Member

# Register your models here.
        
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'nationality', 'area', 'gender', 'dob', 'approve')
    list_filter = ('nationality', 'area', 'gender', 'approve')
    search_fields = ('first_name', 'last_name', 'email_primary', 'email_alternate')
    ordering = ('approve','date_created',)
    actions = ['approve_registration']
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'nationality', 'area', 'gender', 'dob', 'address', 'profile_pic', 'passport', 'civil_id')
        }),
        ('Identification Information', {
            'fields': ('civil_id_number', 'passport_number', 'email_primary', 'email_alternate', 'mobile_number', 'mobile_number_alternate', 'whatsapp_number')
        }),
        ('Health Information', {
            'fields': ('blood_group',)
        }),
        ('Payment Information', {
            'fields': ('payment_period',)
        }),
        ('Other Information', {
            'fields': ('occupation', 'membership_type', 'date_created', 'approve', 'username', 'password')
        }),
    )

class MemberAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'nationality', 'area', 'gender', 'membership_type')
    list_filter = ('nationality', 'area', 'gender')
    search_fields = ('first_name', 'last_name', 'email_primary', 'email_alternate')
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'nationality', 'area', 'gender', 'dob', 'address', 'profile_pic', 'passport', 'civil_id')
        }),
        ('Identification Information', {
            'fields': ('civil_id_number', 'passport_number', 'email_primary', 'email_alternate', 'mobile_number', 'mobile_number_alternate', 'whatsapp_number')
        }),
        ('Health Information', {
            'fields': ('blood_group',)
        }),
        ('Payment Information', {
            'fields': ('payment_period',)
        }),
        ('Other Information', {
            'fields': ('occupation', 'membership_type', 'date_created', 'username', 'password')
        }),
        ('Update Information', {
            'fields': ('status', 'grade', 'expiry', 'frequency')
        }),
    )

admin.site.register(Registration, RegistrationAdmin)
admin.site.register(Member, MemberAdmin)
