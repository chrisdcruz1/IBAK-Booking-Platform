from django.db import models
from court_booking.models import *
from datetime import time
from multiselectfield import MultiSelectField
from court_blocking.models import CourtNumber1, CourtNumber2, CourtNumber3, CourtNumber4, CourtNumber5, CourtNumber6, CourtNumber7, CourtNumber8, CourtNumber9
# Create your models here.


class CourtNumber(models.Model):
    number = models.IntegerField(unique=True)
    # blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Court Number: {self.number}"
    
class MembershipType(models.Model):
    MEMBERSHIP_CHOICES = [
        ('Patron', 'Patron'),
        ('Premium', 'Premium'),
        ('Premium Plus', 'Premium Plus'),
        ('Guest', 'Guest'),
        ('Associate', 'Associate'),
        ('Sponsor', 'Sponsor'),
    ]
    name = models.CharField(max_length=100, choices=MEMBERSHIP_CHOICES)

    def __str__(self):
        return self.name
    
class Setting(models.Model):

    GRADE_CHOICES = [
        ('Lower Intermediate', 'Lower Intermediate'),
        ('Intermediate', 'Intermediate'),
        ('Advance', 'Advance'),
        ('Professional', 'Professional'),
    ]

    grade = models.CharField(max_length=50, choices=GRADE_CHOICES)
    membership_types = models.ManyToManyField('MembershipType')
    court_numbers = models.ManyToManyField('CourtNumber')

    def __str__(self):
        return f"{self.grade}"

    def get_court_numbers(self):
        return ', '.join(map(str, self.court_numbers.all()))

    def get_membership_types(self):
        return ', '.join(map(str, self.membership_types.all()))
    
    def get_accessible_courts(self, grade, membership_type):
        if self.grade == grade and membership_type in [mt.name for mt in self.membership_types.all()]:
            return self.court_numbers.all()
        else:
            return CourtNumber.objects.none()
        
    # def get_accessible_courts_ids(self, grade, membership_type):
    #     accessible_courts = self.get_accessible_courts(grade, membership_type)
    #     return [court.number for court in accessible_courts]

    def get_accessible_courts_ids(self, grade, membership_type, booking_date, time_slot):
        accessible_courts = self.get_accessible_courts(grade, membership_type)
        accessible_courts_ids = []

        for court in accessible_courts:
            if not self.is_court_blocked(court.number, booking_date, time_slot):
                accessible_courts_ids.append(court.number)

        return accessible_courts_ids

    def is_court_blocked(self, court_number, booking_date, time_slot):
        if court_number == 1:
            court = CourtNumber1.objects.filter(time_slot=time_slot, blocked_dates__contains=[booking_date]).exists()
        elif court_number == 2:
            court = CourtNumber2.objects.filter(time_slot=time_slot, blocked_dates__contains=[booking_date]).exists()
        elif court_number == 3:
            court = CourtNumber3.objects.filter(time_slot=time_slot, blocked_dates__contains=[booking_date]).exists()
        elif court_number == 4:
            court = CourtNumber4.objects.filter(time_slot=time_slot, blocked_dates__contains=[booking_date]).exists()
        elif court_number == 5:
            court = CourtNumber5.objects.filter(time_slot=time_slot, blocked_dates__contains=[booking_date]).exists()
        elif court_number == 6:
            court = CourtNumber6.objects.filter(time_slot=time_slot, blocked_dates__contains=[booking_date]).exists()
        elif court_number == 7:
            court = CourtNumber7.objects.filter(time_slot=time_slot, blocked_dates__contains=[booking_date]).exists()
        elif court_number == 8:
            court = CourtNumber8.objects.filter(time_slot=time_slot, blocked_dates__contains=[booking_date]).exists()
        elif court_number == 9:
            court = CourtNumber9.objects.filter(time_slot=time_slot, blocked_dates__contains=[booking_date]).exists()
        else:
            court = False
        return court
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Allotment"

HOUR_CHOICES = [(time(hour, 0), f"{hour:02}:00") for hour in range(24)]

DAY_CHOICES = [
    (0, 'Monday'),
    (1, 'Tuesday'),
    (2, 'Wednesday'),
    (3, 'Thursday'),
    (4, 'Friday'),
    (5, 'Saturday'),
    (6, 'Sunday'),
]
   
class BookingRestriction(models.Model):
    start_time = models.TimeField(choices=HOUR_CHOICES)
    end_time = models.TimeField(choices=HOUR_CHOICES)
    restricted_days = MultiSelectField(choices=DAY_CHOICES, blank=True)  # Store days as comma-separated values

    def __str__(self):
        return f"Booking Restriction from {self.start_time} to {self.end_time} on days {self.restricted_days}"
    
    def get_restricted_days_display(self):
        if not self.restricted_days:
            return "No restrictions"
        return ', '.join([dict(DAY_CHOICES)[int(day)] for day in self.restricted_days])