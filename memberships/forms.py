# from django import forms
# from registration.models import Registration
# from .models import Associate

# class LoginForm(forms.Form):
#     username = forms.CharField(max_length=50)
#     password = forms.CharField(max_length=50, widget=forms.PasswordInput)

# class AssociateRegistrationForm(forms.ModelForm):
#     class Meta:
#         model = Associate
#         fields = ('first_name', 'last_name', 'relationship', 'dob', 'profile_pic', 'passport', 'civil_id', 'blood_group')

#     def __init__(self, *args, **kwargs):
#         super(AssociateRegistrationForm, self).__init__(*args, **kwargs)
#         self.fields['blood_group'].choices = Associate.BLOOD_CHOICES
#         self.fields['relationship'].choices = Associate.RELATIONSHIP_CHOICES