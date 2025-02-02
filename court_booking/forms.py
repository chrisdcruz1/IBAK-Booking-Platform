# from django import forms
# from .models import CourtBooking

# class CourtBookingForm(forms.ModelForm):
#     class Meta:
#         model = CourtBooking
#         fields = ('name', 'booking_date', 'time_slot', 'court_number', 'status')

#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         booking_date = self.initial.get('booking_date') or self.data.get('booking_date')
#         self.fields['time_slot'].choices = self.get_available_time_slots(booking_date)

#     def get_available_time_slots(self, booking_date=None):
#         if booking_date:
#             # Get all booked time slots for the specific booking date
#             booked_time_slots = CourtBooking.objects.filter(booking_date=booking_date).values_list('time_slot', flat=True)
#             # Get all available time slots for the specific booking date (excluding the booked ones)
#             available_time_slots = [slot for slot in CourtBooking.SLOT_CHOICES if slot[0] not in booked_time_slots]
#             return available_time_slots
#         return CourtBooking.SLOT_CHOICES

from django import forms
# from .models import CourtNumber

# class CourtNumberAdminForm(forms.ModelForm):
#     class Meta:
#         model = CourtNumber
#         fields = '__all__'

#     blocked_dates = forms.CharField(
#         widget=forms.TextInput(attrs={'class': 'multidatepicker', 'value': '[]', 'data-date-format': 'dd-mm-yyyy',})
#     )
#         # widgets = {
#         #     'blocked_dates': forms.TextInput(attrs={
#         #         'class': 'multidatepicker',
#         #         'data-date-format': 'yyyy-mm-dd',  # Match your desired format
#         #     }),
#         # }

#     def clean_blocked_dates(self):
#         data = self.cleaned_data['blocked_dates']
#         if not data:
#             return []  # Return an empty list if no dates are provided
#         try:
#             # Parse the dates as a list from the input string
#             dates = data.split(',')
#             return [date.strip() for date in dates]  # Return as a clean list
#         except Exception as e:
#             raise forms.ValidationError("Invalid format for blocked dates. Please select multiple dates.")

#     class Media:
#         # CSS includes for the datepicker and bootstrap (you can use CDN or local files)
#         css = {
#             'all': (
#                 # 'https://cdn.jsdelivr.net/npm/bootstrap@3.4.1/dist/css/bootstrap.min.css',  # Bootstrap CSS
#                 '/static/custom.css',
#                 'https://cdnjs.cloudflare.com/ajax/libs/bootstrap-datepicker/1.9.0/css/bootstrap-datepicker.min.css',  # Datepicker CSS
#             ),
#         }
#         # JavaScript includes for the datepicker and necessary libraries
#         js = (
#             # 'https://cdn.jsdelivr.net/npm/bootstrap@3.4.1/dist/js/bootstrap.min.js',  # Bootstrap JS
#             # 'https://cdnjs.cloudflare.com/ajax/libs/jquery/3.6.0/jquery.min.js',  # jQuery
#             'https://cdnjs.cloudflare.com/ajax/libs/jquery/3.6.0/jquery.min.js',
#             'https://cdnjs.cloudflare.com/ajax/libs/bootstrap-datepicker/1.9.0/js/bootstrap-datepicker.min.js',  # Datepicker JS
#             '/static/custom.js',
#         )
