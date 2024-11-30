from django import forms
from .models import *

class BaseCourtAdminForm(forms.ModelForm):
    blocked_dates = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'multidatepicker',
            'value': '[]',
            'data-date-format': 'dd-mm-yyyy',
        })
    )

    def clean_blocked_dates(self):
        data = self.cleaned_data['blocked_dates']
        if not data or data=='[]':
            return []  # Return an empty list if no dates are provided
        try:
            # Parse the dates as a list from the input string
            dates = data.split(',')
            return [date.strip() for date in dates]  # Return as a clean list
        except Exception as e:
            raise forms.ValidationError("Invalid format for blocked dates. Please select multiple dates.")

    class Media:
        css = {
            'all': (
                '/static/custom.css',
                'https://cdnjs.cloudflare.com/ajax/libs/bootstrap-datepicker/1.9.0/css/bootstrap-datepicker.min.css',  # Datepicker CSS
            ),
        }
        js = (
            'https://cdnjs.cloudflare.com/ajax/libs/jquery/3.6.0/jquery.min.js',
            'https://cdnjs.cloudflare.com/ajax/libs/bootstrap-datepicker/1.9.0/js/bootstrap-datepicker.min.js',  # Datepicker JS
            '/static/customnew.js',
        )

class CourtNumber1AdminForm(BaseCourtAdminForm):
    class Meta:
        model = CourtNumber1
        fields = '__all__'

class CourtNumber2AdminForm(BaseCourtAdminForm):
    class Meta:
        model = CourtNumber2
        fields = '__all__'

class CourtNumber3AdminForm(BaseCourtAdminForm):
    class Meta:
        model = CourtNumber3
        fields = '__all__'

class CourtNumber4AdminForm(BaseCourtAdminForm):
    class Meta:
        model = CourtNumber4
        fields = '__all__'

class CourtNumber5AdminForm(BaseCourtAdminForm):
    class Meta:
        model = CourtNumber5
        fields = '__all__'

class CourtNumber6AdminForm(BaseCourtAdminForm):
    class Meta:
        model = CourtNumber6
        fields = '__all__'

class CourtNumber7AdminForm(BaseCourtAdminForm):
    class Meta:
        model = CourtNumber7
        fields = '__all__'

class CourtNumber8AdminForm(BaseCourtAdminForm):
    class Meta:
        model = CourtNumber8
        fields = '__all__'

class CourtNumber9AdminForm(BaseCourtAdminForm):
    class Meta:
        model = CourtNumber9
        fields = '__all__'