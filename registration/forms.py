# from django import forms
# from .models import *
# from phonenumber_field.formfields import PhoneNumberField

# # forms.py
# class RegistrationForm(forms.ModelForm):
#     class Meta:
#         model = Registration
#         fields = ('first_name','last_name','nationality','area','gender','dob','address',
#                   'blood_group','occupation','civil_id_number','passport_number','profile_pic',
#                   'civil_id','passport','email_primary','email_alternate','mobile_number',
#                   'mobile_number_alternate','payment_period','frequency'
#                 )
#     def __init__(self, *args, **kwargs):
#         super(RegistrationForm, self).__init__(*args, **kwargs)
#         self.fields['nationality'].choices = Registration.NATIONALITY_CHOICES
#         self.fields['area'].choices = Registration.AREA_CHOICES
#         self.fields['gender'].choices = Registration.GENDER_CHOICES
#         self.fields['blood_group'].choices = Registration.BLOOD_CHOICES
#         self.fields['payment_period'].choices = Registration.PERIOD_CHOICES
#         self.fields['frequency'].choices = Registration.FREQUENCY_CHOICES

from django import forms
from .models import Associate

class AssociateRegistrationForm(forms.ModelForm):
    class Meta:
        model = Associate
        fields = '__all__'
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }