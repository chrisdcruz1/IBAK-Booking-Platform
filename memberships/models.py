from django.db import models
from registration.models import Member
# Create your models here.
class PatronManager(models.Manager):
    def get_queryset(self):
        return Member.objects.filter(membership_type="Patron")

class PremiumManager(models.Manager):
    def get_queryset(self):
        return Member.objects.filter(membership_type="Premium")

class PremiumPlusManager(models.Manager):
    def get_queryset(self):
        return Member.objects.filter(membership_type="Premium Plus")

class GuestManager(models.Manager):
    def get_queryset(self):
        return Member.objects.filter(membership_type="Guest")
    
class SponsorManager(models.Manager):
    def get_queryset(self):
        return Member.objects.filter(membership_type="Sponsor")

class Patron(Member):
    objects = PatronManager()

    class Meta:
        proxy = True

    def __str__(self):
        return f"Patron: {self.first_name} {self.last_name}"

class Premium(Member):
    objects = PremiumManager()

    class Meta:
        proxy = True

    def __str__(self):
        return f"Premium: {self.first_name} {self.last_name}"

class PremiumPlus(Member):
    objects = PremiumPlusManager()

    class Meta:
        proxy = True

    def __str__(self):
        return f"Premium Plus: {self.first_name} {self.last_name}"

class Guest(Member):
    objects = GuestManager()

    class Meta:
        proxy = True

    def __str__(self):
        return f"Guest: {self.first_name} {self.last_name}"
    
class Sponsor(Member):
    objects = SponsorManager()

    class Meta:
        proxy = True

    def __str__(self):
        return f"Sponsor: {self.first_name} {self.last_name}"
    
class Associate(models.Model):
    # Add other fields for the Associate model as needed
    RELATIONSHIP_CHOICES = [
        ('Spouse', 'Spouse'),
        ('Son', 'Son'),
        ('Daughter', 'Daughter'),
    ]
    
    BLOOD_CHOICES = [
        ('A+', 'A+'),
        ('B+', 'B+'),
        ('AB+', 'AB+'),
        ('O+', 'O+'),
        ('A-', 'A-'),
        ('B-', 'B-'),
        ('AB-', 'AB-'),
        ('O-', 'O-'),
    ]

    GRADE_CHOICES = [
        ('Lower Intermediate', 'Lower Intermediate'),
        ('Intermediate', 'Intermediate'),
        ('Advance', 'Advance'),
        ('Professional', 'Professional'),
    ]
    
    associated_to = models.ForeignKey(Member, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255, null=True, blank=True)
    dob = models.DateField(blank=True, null=True)
    relationship = models.CharField(max_length=100, choices=RELATIONSHIP_CHOICES, null=True, blank=True)
    profile_pic=models.ImageField(upload_to='pics', null=True, blank=True)
    passport=models.ImageField(upload_to='pics', null=True, blank=True)
    civil_id=models.ImageField(upload_to='pics', null=True, blank=True)
    blood_group=models.CharField(max_length=100, choices=BLOOD_CHOICES, null=True, blank=True)
    grade = models.CharField(max_length=100, choices=GRADE_CHOICES, default='Lower Intermediate')

    def name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Coaching(models.Model):
    DAY_CHOICES = [
        ('Sunday', 'Sunday'),
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
    ]
    member = models.ForeignKey(Member, on_delete=models.SET_NULL, null=True, blank=True)
    associate = models.ForeignKey('Associate', on_delete=models.SET_NULL, null=True, blank=True)
    # For new registrations
    first_name = models.CharField(max_length=255, blank=True, null=True)
    last_name = models.CharField(max_length=255, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    # coaching-specific fields 
    grade = models.CharField(max_length=100, choices=DAY_CHOICES)

    def get_name(self):
        if self.member:
            return self.member.name()
        elif self.associate:
            return self.associate.name()
        else:
            return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.get_name()
    