from django.contrib import admin
from .models import *
from django.http import JsonResponse
from django.urls import path
from memberships.forms import CoachingAdminForm

# Register your models here.
class PatronAdmin(admin.ModelAdmin):
    list_display = ('id','first_name', 'last_name', 'email_primary', 'mobile_number')
    search_fields = ('first_name', 'last_name', 'email_primary', 'mobile_number')
    exclude = ('approve',)
    list_filter = ('nationality', 'area', 'gender')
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

class PremiumAdmin(admin.ModelAdmin):
    list_display = ('id','first_name', 'last_name', 'email_primary', 'mobile_number')
    search_fields = ('first_name', 'last_name', 'email_primary', 'mobile_number')
    exclude = ('approve',)
    list_filter = ('nationality', 'area', 'gender')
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

class PremiumPlusAdmin(admin.ModelAdmin):
    list_display = ('id','first_name', 'last_name', 'email_primary', 'mobile_number')
    search_fields = ('first_name', 'last_name', 'email_primary', 'mobile_number')
    exclude = ('approve',)
    list_filter = ('nationality', 'area', 'gender')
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

class GuestAdmin(admin.ModelAdmin):
    list_display = ('id','first_name', 'last_name', 'email_primary', 'mobile_number')
    search_fields = ('first_name', 'last_name', 'email_primary', 'mobile_number')
    exclude = ('approve',)
    list_filter = ('nationality', 'area', 'gender')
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

class SponsorAdmin(admin.ModelAdmin):
    list_display = ('id','first_name', 'last_name', 'email_primary', 'mobile_number')
    search_fields = ('first_name', 'last_name', 'email_primary', 'mobile_number')
    exclude = ('approve',)
    list_filter = ('nationality', 'area', 'gender')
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

class AssociateAdmin(admin.ModelAdmin):
    list_display = ('id','first_name', 'last_name', 'associated_to', 'relationship','grade')
    list_filter = ('associated_to',)
    search_fields = ('associated_to', 'first_name', 'last_name')

    def associated_to(self, obj):
        return obj.member.first_name + ' ' + obj.member.last_name
    
class CoachingAdmin(admin.ModelAdmin):
    form = CoachingAdminForm
    list_display = ('get_name', 'member', 'associate', 'first_name', 'last_name', 'dob')

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('get_member_info/<int:pk>/', self.admin_site.admin_view(self.get_member_info)),
            path('get_associate_info/<int:pk>/', self.admin_site.admin_view(self.get_associate_info)),
        ]
        return custom_urls + urls

    def get_member_info(self, request, pk):
        member = Member.objects.get(pk=pk)
        return JsonResponse({
            'first_name': member.first_name,
            'last_name': member.last_name,
            'dob': member.dob,
        })

    def get_associate_info(self, request, pk):
        associate = Associate.objects.get(pk=pk)
        return JsonResponse({
            'first_name': associate.first_name,
            'last_name': associate.last_name,
            'dob': associate.dob,
        })

admin.site.register(Coaching, CoachingAdmin)
admin.site.register(Associate, AssociateAdmin)
admin.site.register(Patron, PatronAdmin)
admin.site.register(Premium, PremiumAdmin)
admin.site.register(PremiumPlus, PremiumPlusAdmin)
admin.site.register(Guest, GuestAdmin)
admin.site.register(Sponsor, SponsorAdmin)
