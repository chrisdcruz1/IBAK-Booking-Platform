from django.db import models
from datetime import date, datetime
from memberships.models import Member

# Create your models here.
class MembershipFee(models.Model):

    FREQUENCY_CHOICES = [
        ('January', 'January'),
        ('February', 'February'),
        ('March', 'March'),
        ('April', 'April'),
        ('May', 'May'),
        ('June', 'June'),
        ('July', 'July'),
        ('August', 'August'),
        ('September', 'September'),
        ('October', 'October'),
        ('November', 'November'),
        ('December', 'December'),
        ('January-March-Q1', 'January-March-Q1'),
        ('April-June-Q2', 'April-June-Q2'),
        ('July-September-Q3', 'July-September-Q3'),
        ('October-December-Q4', 'October-December-Q4'),
        ('January-June-H1', 'January-June-H1'),
        ('July-December-H2', 'July-December-H2'),
        ('January-December-A1', 'January-December-A1'),

    ]
    PERIOD_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Quaterly', 'Quaterly'),
        ('Half Yearly', 'Half Yearly'),
        ('Annualy', 'Annualy'),
    ]

    MEMBERSHIP_CHOICES = [
        ('Patron', 'Patron'),
        ('Premium', 'Premium'),
        ('Premium Plus', 'Premium Plus'),
        ('Guest', 'Guest'),
    ]

    acknowledgement = models.CharField(max_length=255)
    recieved_date= models.DateField(default=date.today)
    name = models.ForeignKey(Member, on_delete=models.CASCADE)
    receiver_name = models.CharField(max_length=100, null=True)
    membership_id = models.CharField(max_length=100, null=True)
    membership_type = models.CharField(max_length=255, choices=MEMBERSHIP_CHOICES, null=True)
    payment_period = models.CharField(max_length=255, choices=PERIOD_CHOICES, null=True)
    year = models.DateField(default=datetime.now().year)
    frequency = models.CharField(max_length=255, choices=FREQUENCY_CHOICES, null=True)
    expiry = models.CharField(max_length=50, null=True)
    approve = models.BooleanField(default=False)

    def __str__(self):
        return str(self.name) 
    
class CoachingFee(models.Model):

    FREQUENCY_CHOICES = [
        ('January', 'January'),
        ('February', 'February'),
        ('March', 'March'),
        ('April', 'April'),
        ('May', 'May'),
        ('June', 'June'),
        ('July', 'July'),
        ('August', 'August'),
        ('September', 'September'),
        ('October', 'October'),
        ('November', 'November'),
        ('December', 'December'),
        ('January-March-Q1', 'January-March-Q1'),
        ('April-June-Q2', 'April-June-Q2'),
        ('July-September-Q3', 'July-September-Q3'),
        ('October-December-Q4', 'October-December-Q4'),
        ('January-June-H1', 'January-June-H1'),
        ('July-December-H2', 'July-December-H2'),
        ('January-December-A1', 'January-December-A1'),

    ]
    PERIOD_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Quaterly', 'Quaterly'),
        ('Half Yearly', 'Half Yearly'),
        ('Annualy', 'Annualy'),
    ]

    MEMBERSHIP_CHOICES = [
        ('Patron', 'Patron'),
        ('Premium', 'Premium'),
        ('Premium Plus', 'Premium Plus'),
        ('Guest', 'Guest'),
    ]

    acknowledgement = models.CharField(max_length=255)
    recieved_date= models.DateField(default=date.today)
    name = models.ForeignKey(Member, on_delete=models.CASCADE)
    reciever_name = models.CharField(max_length=100)
    membership_id = models.CharField(max_length=100)
    membership_type = models.CharField(max_length=255, choices=MEMBERSHIP_CHOICES, null=True)
    payment_period = models.CharField(max_length=255, choices=PERIOD_CHOICES, null=True)
    year = models.DateField(default=datetime.now().year)
    frequency = models.CharField(max_length=255, choices=FREQUENCY_CHOICES, null=True)
    expiry = models.DateField(max_length=255)

    def __str__(self):
        return str(self.name) 
    
class TournamentFee(models.Model):

    FREQUENCY_CHOICES = [
        ('January', 'January'),
        ('February', 'February'),
        ('March', 'March'),
        ('April', 'April'),
        ('May', 'May'),
        ('June', 'June'),
        ('July', 'July'),
        ('August', 'August'),
        ('September', 'September'),
        ('October', 'October'),
        ('November', 'November'),
        ('December', 'December'),
        ('January-March-Q1', 'January-March-Q1'),
        ('April-June-Q2', 'April-June-Q2'),
        ('July-September-Q3', 'July-September-Q3'),
        ('October-December-Q4', 'October-December-Q4'),
        ('January-June-H1', 'January-June-H1'),
        ('July-December-H2', 'July-December-H2'),
        ('January-December-A1', 'January-December-A1'),

    ]
    PERIOD_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Quaterly', 'Quaterly'),
        ('Half Yearly', 'Half Yearly'),
        ('Annualy', 'Annualy'),
    ]

    MEMBERSHIP_CHOICES = [
        ('Patron', 'Patron'),
        ('Premium', 'Premium'),
        ('Premium Plus', 'Premium Plus'),
        ('Guest', 'Guest'),
    ]

    acknowledgement = models.CharField(max_length=255)
    recieved_date= models.DateField(default=date.today)
    name = models.ForeignKey(Member, on_delete=models.CASCADE)
    reciever_name = models.CharField(max_length=100)
    membership_id = models.CharField(max_length=100)
    membership_type = models.CharField(max_length=255, choices=MEMBERSHIP_CHOICES, null=True)
    payment_period = models.CharField(max_length=255, choices=PERIOD_CHOICES, null=True)
    year = models.DateField(default=datetime.now().year)
    frequency = models.CharField(max_length=255, choices=FREQUENCY_CHOICES, null=True)
    expiry = models.DateField(max_length=255)

    def __str__(self):
        return str(self.name) 
    
class CourtRental(models.Model):

    FREQUENCY_CHOICES = [
        ('January', 'January'),
        ('February', 'February'),
        ('March', 'March'),
        ('April', 'April'),
        ('May', 'May'),
        ('June', 'June'),
        ('July', 'July'),
        ('August', 'August'),
        ('September', 'September'),
        ('October', 'October'),
        ('November', 'November'),
        ('December', 'December'),
        ('January-March-Q1', 'January-March-Q1'),
        ('April-June-Q2', 'April-June-Q2'),
        ('July-September-Q3', 'July-September-Q3'),
        ('October-December-Q4', 'October-December-Q4'),
        ('January-June-H1', 'January-June-H1'),
        ('July-December-H2', 'July-December-H2'),
        ('January-December-A1', 'January-December-A1'),

    ]
    PERIOD_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Quaterly', 'Quaterly'),
        ('Half Yearly', 'Half Yearly'),
        ('Annualy', 'Annualy'),
    ]

    MEMBERSHIP_CHOICES = [
        ('Patron', 'Patron'),
        ('Premium', 'Premium'),
        ('Premium Plus', 'Premium Plus'),
        ('Guest', 'Guest'),
    ]

    acknowledgement = models.CharField(max_length=255)
    recieved_date= models.DateField(default=date.today)
    name = models.ForeignKey(Member, on_delete=models.CASCADE)
    reciever_name = models.CharField(max_length=100)
    membership_id = models.CharField(max_length=100)
    membership_type = models.CharField(max_length=255, choices=MEMBERSHIP_CHOICES, null=True)
    payment_period = models.CharField(max_length=255, choices=PERIOD_CHOICES, null=True)
    year = models.DateField(default=datetime.now().year)
    frequency = models.CharField(max_length=255, choices=FREQUENCY_CHOICES, null=True)
    expiry = models.DateField(max_length=255)

    def __str__(self):
        return str(self.name) 