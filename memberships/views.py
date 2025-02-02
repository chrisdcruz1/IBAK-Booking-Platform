# from django.shortcuts import render, redirect
# from .forms import *
# from registration.models import Registration
# from .models import *
# from django.urls import reverse

# # Create your views here.
# def login(request):
#     if request.method == 'POST':
#         form = LoginForm(request.POST)
#         if form.is_valid():
#             username = form.cleaned_data['username']
#             password = form.cleaned_data['password']
#             try:
#                 user = Registration.objects.get(username=username, password=password)
#                 # User is authenticated, redirect to a success page
#                 request.session['user_id'] = user.id
#                 return redirect('dashboard')
#             except Registration.DoesNotExist:
#                 # User is not authenticated, show an error message
#                 return render(request, 'auth-login.html', {'error': 'Invalid username or password'})
#     else:
#         form = LoginForm()
#     return render(request, "auth-login.html", {'form':form})

# def dashboard(request):
#     if 'user_id' in request.session:
#         user_id = request.session['user_id']
#         user = Registration.objects.get(id=user_id)
#         associates = Associate.objects.filter(premium_plus=user)
#         associate_count = associates.count()
#         name = user.first_name + ' ' + user.last_name
#         membership_type = user.membership_type
#         status = user.status
#         grade = user.grade
#         return render(request, 'index.html', {'name': name,'associate_count': associate_count, 'membership_type': membership_type, 'status': status, 'grade': grade})
#     else:
#         return redirect('login')
    

# def membership_plans(request):
#     return render(request, "membership-plans.html")

# def my_associates(request):
#     if 'user_id' in request.session:
#         user_id = request.session['user_id']
#         user = Registration.objects.get(id=user_id)
#         associates = Associate.objects.filter(premium_plus=user)
#         return render(request, "my-associates.html", {'associates': associates})
#     else:
#         return redirect('login')

# def court_bookings(request):
#     if 'user_id' in request.session:
#         user_id = request.session['user_id']
#         user = Registration.objects.get(id=user_id)
#         associates = Associate.objects.filter(premium_plus=user)
#         name = user.first_name + ' ' + user.last_name
#         return render(request, "court-bookings.html", {'name':name, 'associates': associates})
#     else:
#         return redirect('login')

# def coaching(request):
#     return render(request, "blank-pages.html")

# def tournament(request):
#     return render(request, "blank-pages.html")

# def profile(request):
#     if 'user_id' in request.session:
#         user_id = request.session['user_id']
#         user = Registration.objects.get(id=user_id)
#         name = user.first_name + ' ' + user.last_name
#         return render(request, "my-profile.html", {'name':name, 'user': user})
#     else:
#         return redirect('login')


# def associate_profile(request, associate_id):
#     associate = Associate.objects.get(id=associate_id)
#     return render(request, "associate-profile.html", {'associate': associate})

# def associate_registration(request):
#     if request.method == 'POST':
#         form = AssociateRegistrationForm(request.POST, request.FILES)
#         print("Form data:", request.POST, request.FILES)
#         if form.is_valid():
#             associate = form.save(commit=False)
#             user_id = request.session['user_id']
#             user = Registration.objects.get(id=user_id)
#             associate.premium_plus = user  # Set premium_plus to the logged-in user
#             associate.save()
#             return redirect(reverse(my_associates))
#         else:
#             print("Form errors:", form.errors)
#     else:
#         form = AssociateRegistrationForm()
#     return render(request, "associate-registration.html", {'form': form, 'BLOOD_CHOICES': Associate.BLOOD_CHOICES, 
#                                                            'RELATIONSHIP_CHOICES': Associate.RELATIONSHIP_CHOICES})

# def book(request):
#     return render(request, "court.html")

