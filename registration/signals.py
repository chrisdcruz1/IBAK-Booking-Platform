from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Registration
from payment.models import MembershipFee
from datetime import timedelta, datetime

# @receiver(post_save, sender=Registration)
# def create_membership_fee(sender, instance, created, **kwargs):
#     if created:  # Only create a MembershipFee if the Registration is newly created
#         print("Creating MembershipFee with the following data:")
#         print(instance)
#         print(f"membership_type: {instance.membership_type}")
#         print(f"payment_period: {instance.payment_period}")
#         print(f"frequency: {instance.frequency}")
#         print(f"expiry: {instance.expiry}")  # Check this value
#         print(f"receiver_name: {'Admin'}")
#         print(f"acknowledgement: {'Payment received'}")

#         print(f"Type of expiry being passed: {type(instance.expiry)}")

#         MembershipFee.objects.create(
#             name=instance,  # Assuming instance is of type Member
#             membership_id='0000',  # Use username or another unique identifier
#             membership_type=instance.membership_type,
#             payment_period=instance.payment_period,
#             frequency=instance.frequency,
#             expiry=instance.expiry,
#             receiver_name='Admin',  # Default value or you can customize it
#             acknowledgement='Payment received',  # Default value or you can customize it
#         )


# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from .models import Registration
# from payment.models import MembershipFee
# from datetime import datetime, timedelta
# from dateutil.relativedelta import relativedelta

# @receiver(post_save, sender=Registration)
# def handle_registration_creation(sender, instance, created, **kwargs):
#     if created:  # Only run when a Registration is created
#         print("Calculating expiry date based on frequency:")
#         print(f"frequency: {instance.frequency}")

#         # Calculate expiry date based on frequency
#         if instance.frequency == 'Monthly':
#             instance.expiry = datetime.now() + relativedelta(months=1)
#         elif instance.frequency == 'Quarterly':
#             instance.expiry = datetime.now() + relativedelta(months=3)
#         elif instance.frequency == 'Annually':
#             instance.expiry = datetime.now() + relativedelta(years=1)
#         elif instance.frequency in ["January", "February", "March", "April", "May", "June", 
#                                      "July", "August", "September", "October", "November", "December"]:
#             # If the frequency is a single month name, set expiry to the end of that month
#             month_number = datetime.strptime(instance.frequency, '%B').month
#             current_year = datetime.now().year
#             instance.expiry = datetime(current_year, month_number, 1) + relativedelta(months=1) - timedelta(days=1)
#         elif '-' in instance.frequency:  # For range frequencies
#             # Example: "January-March"
#             start_month, end_month = instance.frequency.split('-')
#             start_date = datetime.strptime(start_month.strip(), '%B')
#             end_date = datetime.strptime(end_month.strip(), '%B')
#             current_year = datetime.now().year
#             # Set expiry to the end of the range
#             instance.expiry = datetime(current_year, end_date.month, 1) + relativedelta(months=1) - timedelta(days=1)

#         # Save the instance to update the expiry field
#         instance.save()
#         print(f"Set expiry date: {instance.expiry}")

#         print(f"Creating MembershipFee with expiry: {instance.expiry} (type: {type(instance.expiry)})")

#         # Now create the MembershipFee instance
#         MembershipFee.objects.create(
#             name=instance,  # Assuming instance is of type Member
#             membership_id=instance.username,
#             membership_type=instance.membership_type,
#             payment_period=instance.payment_period,
#             frequency=instance.frequency,
#             expiry=instance.expiry,  # Use the calculated expiry
#             receiver_name='Admin',  # Default value
#             acknowledgement='Payment received',  # Default value
#         )
#         print("MembershipFee created successfully.")