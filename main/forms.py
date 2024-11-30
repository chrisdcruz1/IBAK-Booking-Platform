from django import forms
from registration.models import *
from memberships.models import *
from court_booking.models import *

# forms.py
class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ('first_name','last_name','nationality','area','gender','dob','address',
                  'blood_group','occupation','civil_id_number','passport_number','profile_pic',
                  'civil_id','passport','email_primary','email_alternate','mobile_number',
                  'mobile_number_alternate','payment_period','frequency'
                )
    def __init__(self, *args, **kwargs):
        super(RegistrationForm, self).__init__(*args, **kwargs)
        self.fields['nationality'].choices = Registration.NATIONALITY_CHOICES
        self.fields['area'].choices = Registration.AREA_CHOICES
        self.fields['gender'].choices = Registration.GENDER_CHOICES
        self.fields['blood_group'].choices = Registration.BLOOD_CHOICES
        self.fields['payment_period'].choices = Registration.PERIOD_CHOICES
        self.fields['frequency'].choices = Registration.FREQUENCY_CHOICES

class LoginForm(forms.Form):
    username = forms.CharField(max_length=50)
    password = forms.CharField(max_length=50, widget=forms.PasswordInput)

class AssociateRegistrationForm(forms.ModelForm):
    class Meta:
        model = Associate
        fields = ('first_name', 'last_name', 'relationship', 'dob', 'profile_pic', 'passport', 'civil_id', 'blood_group')

    def __init__(self, *args, **kwargs):
        super(AssociateRegistrationForm, self).__init__(*args, **kwargs)
        self.fields['blood_group'].choices = Associate.BLOOD_CHOICES
        self.fields['relationship'].choices = Associate.RELATIONSHIP_CHOICES

class CourtBookingForm(forms.ModelForm):
    class Meta:
        model = CourtBooking
        fields = ('parent', 'associate', 'booking_date', 'time_slot', 'court_number')

    def __init__(self, *args, **kwargs):
        view = kwargs.pop('view', None)  # Get the view instance
        super(CourtBookingForm, self).__init__(*args, **kwargs)
        if view:
            self.fields['booking_date'].choices = view.get_booking_date_choices()
            self.fields['time_slot'].choices = CourtBooking.SLOT_CHOICES

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #     self.fields['side'].queryset = self.get_available_sides()
    #     self.fields['court_number'].queryset = self.get_available_court_numbers()
    #     self.fields['time_slot'].queryset = self.get_available_time_slots()
    #     self.fields['booking_date'].queryset = self.get_available_booking_dates()

    # def get_available_sides(self):
    #     booked_sides = CourtBooking.objects.filter(booking_date=self.fields['booking_date'].value(), time_slot=self.fields['time_slot'].value(), court_number=self.fields['court_number'].value()).values_list('side', flat=True)
    #     available_sides = [side for side in CourtBooking.SIDE_CHOICES if side[0] not in booked_sides]
    #     return available_sides

    # def get_available_court_numbers(self):
    #     booked_court_numbers = CourtBooking.objects.filter(booking_date=self.fields['booking_date'].value(), time_slot=self.fields['time_slot'].value()).values_list('court_number', flat=True)
    #     available_court_numbers = [court_number for court_number in CourtBooking.COURT_CHOICES if court_number[0] not in booked_court_numbers]
    #     return available_court_numbers

    # def get_available_time_slots(self):
    #     booked_time_slots = CourtBooking.objects.filter(booking_date=self.fields['booking_date'].value()).values_list('time_slot', flat=True)
    #     available_time_slots = [time_slot for time_slot in CourtBooking.SLOT_CHOICES if time_slot[0] not in booked_time_slots]
    #     return available_time_slots

    # def get_available_booking_dates(self):
    #     booked_booking_dates = CourtBooking.objects.values_list('booking_date', flat=True)
    #     available_booking_dates = [booking_date for booking_date in CourtBooking.BOOKING_DATE_CHOICES if booking_date[0] not in booked_booking_dates]
    #     return available_booking_dates

    # def get_available_time_slots():
    #     booked_time_slots = CourtBooking.objects.values_list('time_slot', flat=True)
    #     available_time_slots = [time_slot for time_slot in CourtBooking.SLOT_CHOICES if time_slot[0] not in booked_time_slots]
    #     return available_time_slots

    # def get_available_booking_dates():
    #     booked_booking_dates = CourtBooking.objects.values_list('booking_date', flat=True)
    #     available_booking_dates = [booking_date for booking_date in CourtBooking.BOOKING_DATE_CHOICES if booking_date[0] not in booked_booking_dates]
    #     return available_booking_dates

    # def get_available_court_numbers():
    #     booked_court_numbers = CourtBooking.objects.values_list('court_number', flat=True)
    #     available_court_numbers = [court_number for court_number in CourtBooking.COURT_CHOICES if court_number[0] not in booked_court_numbers]
    #     return available_court_numbers

    # def get_available_sides():
    #     booked_sides = CourtBooking.objects.values_list('side', flat=True)
    #     available_sides = [side for side in CourtBooking.SIDE_CHOICES if side[0] not in booked_sides]
    #     return available_sides