from django.db import models

SLOT_CHOICES = [
        ('', 'Select a time slot'),
        ('5:00 PM - 6:00 PM', '5:00 PM - 6:00 PM'),
        ('6:00 PM - 7:00 PM', '6:00 PM - 7:00 PM'),
        ('7:00 PM - 8:00 PM', '7:00 PM - 8:00 PM'),
        ('8:00 PM - 9:00 PM', '8:00 PM - 9:00 PM'),
        ('9:00 PM - 10:00 PM', '9:00 PM - 10:00 PM'),
    ]

# Create your models here.
class CourtNumber1(models.Model):

    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Time Slot: {self.time_slot}"
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Number 1"

    
class CourtNumber2(models.Model):

    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Time Slot: {self.time_slot}"
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Number 2"
    
class CourtNumber3(models.Model):

    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Time Slot: {self.time_slot}"
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Number 3"

class CourtNumber4(models.Model):

    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Time Slot: {self.time_slot}"
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Number 4"
    
class CourtNumber5(models.Model):

    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Time Slot: {self.time_slot}"
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Number 5"
    
class CourtNumber6(models.Model):

    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Time Slot: {self.time_slot}"
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Number 6"

class CourtNumber7(models.Model):

    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Time Slot: {self.time_slot}"
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Number 7"

class CourtNumber8(models.Model):

    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Time Slot: {self.time_slot}"
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Number 8"

class CourtNumber9(models.Model):

    time_slot = models.CharField(max_length=255, choices=SLOT_CHOICES, null=True)
    blocked_dates = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Time Slot: {self.time_slot}"
    
    class Meta:
        # verbose_name = "Court Number 1"
        verbose_name_plural = "Court Number 9"