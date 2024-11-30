from django.db import models
from memberships.models import Associate
from registration.models import Member

# Create your models here.

class CourtBooking(models.Model):
    COURT_CHOICES = [
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5'),
        ('6', '6'),
        ('7', '7'),
        ('8', '8'),
        ('9', '9'),
    ]

    SIDE_CHOICES = [
        ('Top-left', 'Top-left'),
        ('Top-right', 'Top-right'),
        ('Bottom-left', 'Bottom-left'),
        ('Bottom-right', 'Bottom-right'),
    ]
    
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Expired', 'Expired'),
        ('Cancelled', 'Cancelled'),
    ]

    SLOT_CHOICES = [
        ('', 'Select a time slot'),
        ('5:00 PM - 6:00 PM', '5:00 PM - 6:00 PM'),
        ('6:00 PM - 7:00 PM', '6:00 PM - 7:00 PM'),
        ('7:00 PM - 8:00 PM', '7:00 PM - 8:00 PM'),
        ('8:00 PM - 9:00 PM', '8:00 PM - 9:00 PM'),
        ('9:00 PM - 10:00 PM', '9:00 PM - 10:00 PM'),
    ]

    # membership_type = models.CharField(max_length=255, choices=MEMBERSHIP_CHOICES, null=True)
    parent = models.ForeignKey(Member, on_delete=models.CASCADE, null=True, blank=True)
    associate = models.ForeignKey(Associate, on_delete=models.CASCADE, null=True, blank=True)
    booking_date = models.CharField(max_length=20)
    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    court_number = models.CharField(max_length=100, choices=COURT_CHOICES, null=True, blank=True)
    side = models.CharField(max_length=100, choices=SIDE_CHOICES, null=True, blank=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Active', null=True, blank=True)

    def __str__(self):
        if self.parent:
            return str(self.parent)
        elif self.associate:
            return str(self.associate)
        else:
            return "No name selected"

    @property
    def name(self):
        if self.parent:
            return self.parent.name
        elif self.associate:
            return self.associate.name
        else:
            return "No name selected"
        
    class Meta:
        unique_together = ('court_number', 'time_slot', 'booking_date', 'side')
        
# class Setting(models.Model):

#     GRADE_CHOICES = [
#         ('Lower Intermediate', 'Lower Intermediate'),
#         ('Intermediate', 'Intermediate'),
#         ('Advance', 'Advance'),
#         ('Professional', 'Professional'),
#     ]

#     grade = models.CharField(max_length=50, choices=GRADE_CHOICES)
#     membership_types = models.ManyToManyField('MembershipType')
#     court_numbers = models.ManyToManyField('CourtNumber')

#     def __str__(self):
#         return f"{self.grade}"

#     def get_court_numbers(self):
#         return ', '.join(map(str, self.court_numbers.all()))

#     def get_membership_types(self):
#         return ', '.join(map(str, self.membership_types.all()))
    
#     def get_accessible_courts(self, grade, membership_type):
#         if self.grade == grade and membership_type in [mt.name for mt in self.membership_types.all()]:
#             return self.court_numbers.all()
#         else:
#             return CourtNumber.objects.none()
        
#     def get_accessible_courts_ids(self, grade, membership_type):
#         accessible_courts = self.get_accessible_courts(grade, membership_type)
#         return [court.number for court in accessible_courts]

# class MembershipType(models.Model):
#     MEMBERSHIP_CHOICES = [
#         ('Patron', 'Patron'),
#         ('Premium', 'Premium'),
#         ('Premium Plus', 'Premium Plus'),
#         ('Guest', 'Guest'),
#         ('Associate', 'Associate'),
#         ('Sponsor', 'Sponsor'),
#     ]
#     name = models.CharField(max_length=100, choices=MEMBERSHIP_CHOICES)

#     def __str__(self):
#         return self.name
    
# class CourtNumber(models.Model):
#     number = models.IntegerField(unique=True)
#     blocked_dates = models.JSONField(null=True, blank=True)

#     def __str__(self):
#         return f"Court Number: {self.number}"


