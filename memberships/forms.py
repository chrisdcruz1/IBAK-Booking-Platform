from django.contrib import admin
from django import forms
from .models import Coaching, Associate
from registration.models import Member

class CoachingAdminForm(forms.ModelForm):
    class Meta:
        model = Coaching
        fields = '__all__'

    class Media:
        js = ('admin/js/coaching_autofill.js',)  # You will create this JS file

# @admin.register(Coaching)
class CoachingAdmin(admin.ModelAdmin):
    form = CoachingAdminForm

    # Optional: To show fields in admin list
    list_display = ('get_name', 'member', 'associate', 'first_name', 'last_name', 'dob')

# ...register other models as needed...