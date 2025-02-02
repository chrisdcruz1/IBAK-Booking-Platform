# from django.shortcuts import render,redirect
# from .forms import RegistrationForm
# from .models import Registration
# from django.urls import reverse
# from webpage.views import homepage

# # Create your views here.
# def registration(request):
#     if request.method == 'POST':
#         form = RegistrationForm(request.POST, request.FILES)
#         print("Form data:", request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect(reverse(homepage))  # redirect to homepage
#         else:
#             print("Form errors:", form.errors)
#             print("no")
#     else:
#         form = RegistrationForm()

#     return render(request, 'registration.html', {'form': form,'NATIONALITY_CHOICES': Registration.NATIONALITY_CHOICES, 
#                                                  'AREA_CHOICES': Registration.AREA_CHOICES, 
#                                                  'GENDER_CHOICES': Registration.GENDER_CHOICES, 
#                                                  'BLOOD_CHOICES': Registration.BLOOD_CHOICES, 
#                                                  'PERIOD_CHOICES': Registration.PERIOD_CHOICES, 
#                                                  'FREQUENCY_CHOICES': Registration.FREQUENCY_CHOICES})

