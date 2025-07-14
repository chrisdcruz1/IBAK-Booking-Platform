from django.db import models
from memberships.models import Associate
from django.core.exceptions import ValidationError
from registration.models import Member
from datetime import datetime, timedelta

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

    # SIDE_CHOICES = [
    #     ('Top-left', 'Top-left'),
    #     ('Top-right', 'Top-right'),
    #     ('Bottom-left', 'Bottom-left'),
    #     ('Bottom-right', 'Bottom-right'),
    # ]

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

    parent = models.ForeignKey(Member, on_delete=models.CASCADE, null=True, blank=True)
    associate = models.ForeignKey(Associate, on_delete=models.CASCADE, null=True, blank=True)
    booking_date = models.CharField(max_length=20)
    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    court_number = models.CharField(max_length=100, choices=COURT_CHOICES, null=True, blank=True)
    # side = models.CharField(max_length=100, choices=SIDE_CHOICES, null=True, blank=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Active', null=True, blank=True)

    def __str__(self):
        # if self.parent:
        #     return str(self.parent)
        # elif self.associate:
        #     return str(self.associate)
        # else:
        #     return "No name selected"
        if hasattr(self, "parent") and self.parent:
            name = self.parent.name() if callable(self.parent.name) else self.parent.name
        elif hasattr(self, "associate") and self.associate:
            name = self.associate.name() if callable(self.associate.name) else self.associate.name
        else:
            name = "Unknown"
        return f"{name} (Court {self.court_number})"

    @property
    def name(self):
        if self.parent:
            return self.parent.name
        elif self.associate:
            return self.associate.name
        else:
            return "No name selected"
        
    def check_existing_booking(self):
        booking_date = datetime.strptime(self.booking_date, '%d-%m-%Y')
        previous_date = booking_date - timedelta(days=1)
        
        if self.parent:
            return CourtBooking.objects.filter(
                parent=self.parent, 
                booking_date__in=[self.booking_date, previous_date.strftime('%d-%m-%Y')]
            ).exists()
        elif self.associate:
            return CourtBooking.objects.filter(
                associate=self.associate, 
                booking_date__in=[self.booking_date, previous_date.strftime('%d-%m-%Y')]
            ).exists()
        return False
    
    def clean(self):
        # Count existing bookings for this court, slot, and date
        count = CourtBooking.objects.filter(
            court_number=self.court_number,
            time_slot=self.time_slot,
            booking_date=self.booking_date
        ).count()
        # If this is a new booking (no pk yet), or changing to a new slot
        if not self.pk or CourtBooking.objects.get(pk=self.pk).court_number != self.court_number:
            if count >= 4:
                raise ValidationError("Maximum 4 bookings allowed per court, time slot, and date.")

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)




