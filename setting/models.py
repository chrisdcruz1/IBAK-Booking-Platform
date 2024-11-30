from django.db import models
from court_booking.models import *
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
        
    def get_accessible_courts_ids(self, grade, membership_type):
        accessible_courts = self.get_accessible_courts(grade, membership_type)
        return [court.number for court in accessible_courts]
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Allotment"
   
