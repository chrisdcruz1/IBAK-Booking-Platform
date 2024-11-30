from django.shortcuts import render, redirect
from .forms import *
from django.http import Http404, HttpResponse
from django.core.exceptions import ObjectDoesNotExist
from setting.models import *
from django.db.models import Q
from django.utils import timezone

# Create your views here.
def homepage(request):
    return render(request,"home.html")

def registrationpage(request):
    return render(request, "registration-plans.html")

def registration(request, membership_type):
    if request.method == 'POST':
        form = RegistrationForm(request.POST, request.FILES)
        print(membership_type)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.membership_type = membership_type
            registration.update_expiry_and_status()
            registration.save()
            return redirect(homepage)
        else:
            print("Form errors:", form.errors)
    else:
        form = RegistrationForm()
    return render(request, 'registration.html', {'form': form, 'membership_type': membership_type,
                                                 'NATIONALITY_CHOICES': Registration.NATIONALITY_CHOICES, 
                                                 'AREA_CHOICES': Registration.AREA_CHOICES, 
                                                 'GENDER_CHOICES': Registration.GENDER_CHOICES, 
                                                 'BLOOD_CHOICES': Registration.BLOOD_CHOICES, 
                                                 'PERIOD_CHOICES': Registration.PERIOD_CHOICES, 
                                                 'FREQUENCY_CHOICES': Registration.FREQUENCY_CHOICES})

def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            try:
                user = Registration.objects.get(username=username, password=password)
                # User is authenticated, redirect to a success page
                request.session['user_id'] = user.id
                return redirect('dashboard')
            except Registration.DoesNotExist:
                # User is not authenticated, show an error message
                return render(request, 'auth-login.html', {'error': 'Invalid username or password'})
    else:
        form = LoginForm()
    return render(request, "auth-login.html", {'form':form})

def dashboard(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)
        associate_count = associates.count()
        name = user.first_name + ' ' + user.last_name
        membership_type = user.membership_type
        status = user.status
        grade = user.grade
        return render(request, 'index.html', {'name': name,'associate_count': associate_count, 'membership_type': membership_type, 'status': status, 'grade': grade})
    else:
        return redirect('login')
    

def membership_plans(request):
    return render(request, "membership-plans.html")

def my_associates(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)
        return render(request, "my-associates.html", {'associates': associates})
    else:
        return redirect('login')

def rentals(request):
    return render(request, "court-rental2.html")

def friends(request):
    return render(request, "my-friends.html")

def bookings(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)   
        name = user.first_name + ' ' + user.last_name
        return render(request, "court-bookings.html", {'user':user ,'name':name, 'associates': associates})
    else:
        return redirect('login')

def get_booking_date_choices():
    today = timezone.now().date()
    tomorrow = today + timezone.timedelta(days=1)
    return [
        (today.strftime('%d-%m-%Y'), today.strftime('%d-%m-%Y')),
        (tomorrow.strftime('%d-%m-%Y'), tomorrow.strftime('%d-%m-%Y')),
    ]

def get_setting(grade, membership_type):
    try:
        setting = Setting.objects.get(grade=grade, membership_types__name=membership_type)
        return setting
    except Setting.DoesNotExist:
        return None
    
def court_booking(request, booker_name):
    try:
        first_name, last_name = booker_name.split()
        user = Registration.objects.get(first_name=first_name, last_name=last_name)
        membership_type = user.membership_type
        grade = user.grade
    except:
        try:
            first_name, last_name = booker_name.split()
            associate = Associate.objects.get(first_name=first_name, last_name=last_name)
            membership_type = associate.associated_to.membership_type
            grade = associate.grade
        except Associate.DoesNotExist:
            return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
        
    info = CourtBooking.objects.all()
    print(info)
    booking_date_choices = get_booking_date_choices()
    # form = CourtBookingForm(view=your_view_function)  # Pass the view instance

    court1_topleft = 'Top-left'
    court1_topright = 'Top-right'
    court1_bottomleft = 'Bottom-left'
    court1_bottomright = 'Bottom-right'
    court2_bottomright = 'Bottom-right'
    court3_bottomright = 'Bottom-right'
    court4_bottomright = 'Bottom-right'
    court5_bottomright = 'Bottom-right'
    court2_topleft = 'Top-left'
    court3_topleft = 'Top-left'
    court4_topleft = 'Top-left'
    court5_topleft = 'Top-left'
    court2_topright = 'Top-right'
    court3_topright = 'Top-right'
    court4_topright = 'Top-right'
    court5_topright = 'Top-right'
    court2_bottomleft = 'Bottom-left'
    court3_bottomleft = 'Bottom-left'
    court4_bottomleft = 'Bottom-left'
    court5_bottomleft = 'Bottom-left'
    court6_topleft = 'Top-left'
    court6_topright = 'Top-right'
    court6_bottomleft = 'Bottom-left'
    court6_bottomright = 'Bottom-right'
    court7_topleft = 'Top-left'
    court7_topright = 'Top-right'
    court7_bottomleft = 'Bottom-left'
    court7_bottomright = 'Bottom-right'
    court8_topleft = 'Top-left'
    court8_topright = 'Top-right'
    court8_bottomleft = 'Bottom-left'
    court8_bottomright = 'Bottom-right'
    court9_topleft = 'Top-left'
    court9_topright = 'Top-right'
    court9_bottomleft = 'Bottom-left'
    court9_bottomright = 'Bottom-right'


    if request.method == 'POST':
        form = CourtBookingForm(request.POST)
        print("Form data:", request.POST)
        if form.is_valid():
            # court = request.POST.get('action')
            time_slot = form.cleaned_data['time_slot']
            booking_date = form.cleaned_data['booking_date']
            court_booking = form.save(commit=False)
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='1', side='Top-left')
                court1_topleft = booking.name
            except CourtBooking.DoesNotExist:
                court1_topleft = 'Top-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='1', side='Top-right')
                court1_topright = booking.name
            except CourtBooking.DoesNotExist:
                court1_topright = 'Top-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='1', side='Bottom-left')
                court1_bottomleft = booking.name
            except CourtBooking.DoesNotExist:
                court1_bottomleft = 'Bottom-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='1', side='Bottom-right')
                court1_bottomright = booking.name
            except CourtBooking.DoesNotExist:
                court1_bottomright = 'Bottom-right'

            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='2', side='Top-left')
                court2_topleft = booking.name
            except CourtBooking.DoesNotExist:
                court2_topleft = 'Top-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='2', side='Top-right')
                court2_topright = booking.name
            except CourtBooking.DoesNotExist:
                court2_topright = 'Top-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='2', side='Bottom-left')
                court2_bottomleft = booking.name
            except CourtBooking.DoesNotExist:
                court2_bottomleft = 'Bottom-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='2', side='Bottom-right')
                court2_bottomright = booking.name
            except CourtBooking.DoesNotExist:
                court2_bottomright = 'Bottom-right'

            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='3', side='Top-left')
                court3_topleft = booking.name
            except CourtBooking.DoesNotExist:
                court3_topleft = 'Top-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='3', side='Top-right')
                court3_topright = booking.name
            except CourtBooking.DoesNotExist:
                court3_topright = 'Top-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='3', side='Bottom-left')
                court3_bottomleft = booking.name
            except CourtBooking.DoesNotExist:
                court3_bottomleft = 'Bottom-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='3', side='Bottom-right')
                court3_bottomright = booking.name
            except CourtBooking.DoesNotExist:
                court3_bottomright = 'Bottom-right'

            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='4', side='Top-left')
                court4_topleft = booking.name
            except CourtBooking.DoesNotExist:
                court4_topleft = 'Top-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='4', side='Top-right')
                court4_topright = booking.name
            except CourtBooking.DoesNotExist:
                court4_topright = 'Top-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='4', side='Bottom-left')
                court4_bottomleft = booking.name
            except CourtBooking.DoesNotExist:
                court4_bottomleft = 'Bottom-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='4', side='Bottom-right')
                court4_bottomright = booking.name
            except CourtBooking.DoesNotExist:
                court4_bottomright = 'Bottom-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='5', side='Top-left')
                court5_topleft = booking.name
            except CourtBooking.DoesNotExist:
                court5_topleft = 'Top-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='5', side='Top-right')
                court5_topright = booking.name
            except CourtBooking.DoesNotExist:
                court5_topright = 'Top-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='5', side='Bottom-left')
                court5_bottomleft = booking.name
            except CourtBooking.DoesNotExist:
                court5_bottomleft = 'Bottom-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='5', side='Bottom-right')
                court5_bottomright = booking.name
            except CourtBooking.DoesNotExist:
                court5_bottomright = 'Bottom-right'

            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='6', side='Top-left')
                court6_topleft = booking.name
            except CourtBooking.DoesNotExist:
                court6_topleft = 'Top-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='6', side='Top-right')
                court6_topright = booking.name
            except CourtBooking.DoesNotExist:
                court6_topright = 'Top-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='6', side='Bottom-left')
                court6_bottomleft = booking.name
            except CourtBooking.DoesNotExist:
                court6_bottomleft = 'Bottom-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='6', side='Bottom-right')
                court6_bottomright = booking.name
            except CourtBooking.DoesNotExist:
                court6_bottomright = 'Bottom-right'

            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='7', side='Top-left')
                court7_topleft = booking.name
            except CourtBooking.DoesNotExist:
                court7_topleft = 'Top-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='7', side='Top-right')
                court7_topright = booking.name
            except CourtBooking.DoesNotExist:
                court7_topright = 'Top-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='7', side='Bottom-left')
                court7_bottomleft = booking.name
            except CourtBooking.DoesNotExist:
                court7_bottomleft = 'Bottom-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='7', side='Bottom-right')
                court7_bottomright = booking.name
            except CourtBooking.DoesNotExist:
                court7_bottomright = 'Bottom-right'

            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='8', side='Top-left')
                court8_topleft = booking.name
            except CourtBooking.DoesNotExist:
                court8_topleft = 'Top-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='8', side='Top-right')
                court8_topright = booking.name
            except CourtBooking.DoesNotExist:
                court8_topright = 'Top-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='8', side='Bottom-left')
                court8_bottomleft = booking.name
            except CourtBooking.DoesNotExist:
                court8_bottomleft = 'Bottom-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='8', side='Bottom-right')
                court8_bottomright = booking.name
            except CourtBooking.DoesNotExist:
                court8_bottomright = 'Bottom-right'

            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='9', side='Top-left')
                court9_topleft = booking.name
            except CourtBooking.DoesNotExist:
                court9_topleft = 'Top-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='9', side='Top-right')
                court9_topright = booking.name
            except CourtBooking.DoesNotExist:
                court9_topright = 'Top-right'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='9', side='Bottom-left')
                court9_bottomleft = booking.name
            except CourtBooking.DoesNotExist:
                court9_bottomleft = 'Bottom-left'
            
            try:
                booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number='9', side='Bottom-right')
                court9_bottomright = booking.name
            except CourtBooking.DoesNotExist:
                court9_bottomright = 'Bottom-right'
            
            action = request.POST.get('action')
            print(action)

            if action == 'button_topleft_1':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="1"
                    court_booking.side="Top-left"
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="1"
                        court_booking.side="Top-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_topright_1':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="1"
                    court_booking.side="Top-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="1"
                        court_booking.side="Top-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomleft_1':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="1"
                    court_booking.side="Bottom-left"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="1"
                        court_booking.side="Bottom-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomright_1':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="1"
                    court_booking.side="Bottom-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="1"
                        court_booking.side="Bottom-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            
            elif action == 'button_topleft_2':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="2"
                    court_booking.side="Top-left"
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="2"
                        court_booking.side="Top-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_topright_2':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="2"
                    court_booking.side="Top-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="2"
                        court_booking.side="Top-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomleft_2':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="2"
                    court_booking.side="Bottom-left"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="2"
                        court_booking.side="Bottom-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomright_2':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="2"
                    court_booking.side="Bottom-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="2"
                        court_booking.side="Bottom-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)

            elif action == 'button_topleft_3':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="3"
                    court_booking.side="Top-left"
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="3"
                        court_booking.side="Top-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_topright_3':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="3"
                    court_booking.side="Top-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="3"
                        court_booking.side="Top-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomleft_3':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="3"
                    court_booking.side="Bottom-left"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="3"
                        court_booking.side="Bottom-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomright_3':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="3"
                    court_booking.side="Bottom-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="3"
                        court_booking.side="Bottom-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
                    
            elif action == 'button_topleft_4':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="4"
                    court_booking.side="Top-left"
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="4"
                        court_booking.side="Top-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_topright_4':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="4"
                    court_booking.side="Top-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="4"
                        court_booking.side="Top-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomleft_4':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="4"
                    court_booking.side="Bottom-left"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="4"
                        court_booking.side="Bottom-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomright_4':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="4"
                    court_booking.side="Bottom-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="4"
                        court_booking.side="Bottom-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
                    
            elif action == 'button_topleft_5':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="5"
                    court_booking.side="Top-left"
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="5"
                        court_booking.side="Top-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_topright_5':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="5"
                    court_booking.side="Top-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="5"
                        court_booking.side="Top-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomleft_5':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="5"
                    court_booking.side="Bottom-left"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="5"
                        court_booking.side="Bottom-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomright_5':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="5"
                    court_booking.side="Bottom-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="5"
                        court_booking.side="Bottom-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
                    
            elif action == 'button_topleft_6':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="6"
                    court_booking.side="Top-left"
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="6"
                        court_booking.side="Top-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_topright_6':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="6"
                    court_booking.side="Top-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="6"
                        court_booking.side="Top-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomleft_6':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="6"
                    court_booking.side="Bottom-left"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="6"
                        court_booking.side="Bottom-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomright_6':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="6"
                    court_booking.side="Bottom-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="6"
                        court_booking.side="Bottom-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)

            elif action == 'button_topleft_7':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="7"
                    court_booking.side="Top-left"
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="7"
                        court_booking.side="Top-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_topright_7':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="7"
                    court_booking.side="Top-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="7"
                        court_booking.side="Top-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomleft_7':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="7"
                    court_booking.side="Bottom-left"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="7"
                        court_booking.side="Bottom-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomright_7':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="7"
                    court_booking.side="Bottom-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="7"
                        court_booking.side="Bottom-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
                    
            elif action == 'button_topleft_8':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="8"
                    court_booking.side="Top-left"
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="8"
                        court_booking.side="Top-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_topright_8':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="8"
                    court_booking.side="Top-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="8"
                        court_booking.side="Top-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomleft_8':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="8"
                    court_booking.side="Bottom-left"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="8"
                        court_booking.side="Bottom-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomright_8':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="8"
                    court_booking.side="Bottom-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="8"
                        court_booking.side="Bottom-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
                    
            elif action == 'button_topleft_9':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="9"
                    court_booking.side="Top-left"
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="9"
                        court_booking.side="Top-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_topright_9':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="9"
                    court_booking.side="Top-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="9"
                        court_booking.side="Top-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomleft_9':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="9"
                    court_booking.side="Bottom-left"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="9"
                        court_booking.side="Bottom-left"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            elif action == 'button_bottomright_9':
                try:
                    first_name, last_name = booker_name.split()
                    user = Registration.objects.get(first_name=first_name , last_name=last_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number="9"
                    court_booking.side="Bottom-right"
                    court_booking.save()
                    return redirect(bookings)
                except :
                    try:
                        first_name, last_name = booker_name.split()
                        associate = Associate.objects.get(first_name=first_name , last_name=last_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number="9"
                        court_booking.side="Bottom-right"
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        print("Error: booker_name is neither a user nor an associate")
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)

        else:
            print("Form errors:", form.errors)
    else:
        form = CourtBookingForm()

    setting = get_setting(grade, membership_type)
    accessible_courts_ids = setting.get_accessible_courts_ids(grade, membership_type)
    print(accessible_courts_ids)

    all_courts = [
        {'id': 1, 'topleft': court1_topleft, 'topright': court1_topright, 'bottomleft': court1_bottomleft, 'bottomright': court1_bottomright},
        {'id': 2, 'topleft': court2_topleft, 'topright': court2_topright, 'bottomleft': court2_bottomleft, 'bottomright': court2_bottomright},
        {'id': 3, 'topleft': court3_topleft, 'topright': court3_topright, 'bottomleft': court3_bottomleft, 'bottomright': court3_bottomright},
        {'id': 4, 'topleft': court4_topleft, 'topright': court4_topright, 'bottomleft': court4_bottomleft, 'bottomright': court4_bottomright},
        {'id': 5, 'topleft': court5_topleft, 'topright': court5_topright, 'bottomleft': court5_bottomleft, 'bottomright': court5_bottomright},
        {'id': 6, 'topleft': court6_topleft, 'topright': court6_topright, 'bottomleft': court6_bottomleft, 'bottomright': court6_bottomright},
        {'id': 7, 'topleft': court7_topleft, 'topright': court7_topright, 'bottomleft': court7_bottomleft, 'bottomright': court7_bottomright},
        {'id': 8, 'topleft': court8_topleft, 'topright': court8_topright, 'bottomleft': court8_bottomleft, 'bottomright': court8_bottomright},
        {'id': 9, 'topleft': court9_topleft, 'topright': court9_topright, 'bottomleft': court9_bottomleft, 'bottomright': court9_bottomright},
    ]

    courts = [court for court in all_courts if court['id'] in accessible_courts_ids]

    return render(request, 'court.html', {'form': form, 'time_slot': CourtBooking.SLOT_CHOICES, 'booking_date': booking_date_choices, 'grade': grade, 'courts': courts})

# create a loop for court_booking view function 
# create court rental, court selection criteria
# create court blocking feature in court numbers model
# create automatic payment after registration, error in registring payment due to date issue

def view_booking(request, booker_name):
    bookings = CourtBooking.objects.filter(
        Q(parent__first_name=booker_name.split()[0], parent__last_name=booker_name.split()[1]) |
        Q(associate__first_name=booker_name.split()[0], associate__last_name=booker_name.split()[1])
    )
    return render(request, 'view-bookings.html', {'bookings': bookings})
    

def coaching(request):
    return render(request, "blank-pages.html")

def tournament(request):
    return render(request, "blank-pages.html")

def profile(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        name = user.first_name + ' ' + user.last_name
        return render(request, "my-profile.html", {'name':name, 'user': user})
    else:
        return redirect('login')

def associate_profile(request, associate_name):
    try:
        associate = Associate.objects.get(first_name=associate_name)
    except ObjectDoesNotExist:
        raise Http404("Associate does not exist")
    
    return render(request, "associate-profile.html", {'associate': associate})

def associate_registration(request):
    if request.method == 'POST':
        form = AssociateRegistrationForm(request.POST, request.FILES)
        print("Form data:", request.POST, request.FILES)
        if form.is_valid():
            associate = form.save(commit=False)
            user_id = request.session['user_id']
            user = Registration.objects.get(id=user_id)
            associate.associated_to = user  # Set premium_plus to the logged-in user
            associate.save()
            return redirect(my_associates)
        else:
            print("Form errors:", form.errors)
    else:
        form = AssociateRegistrationForm()
    return render(request, "associate-registration.html", {'form': form, 'BLOOD_CHOICES': Associate.BLOOD_CHOICES, 
                                                           'RELATIONSHIP_CHOICES': Associate.RELATIONSHIP_CHOICES})

def court_booking_new(request, booker_name):
    try:
        user = Registration.objects.get(first_name=booker_name)
        membership_type = user.membership_type
        grade = user.grade
    except:
        try:
            associate = Associate.objects.get(first_name=booker_name)
            membership_type = associate.associated_to.membership_type
            grade = associate.grade
        except Associate.DoesNotExist:
            return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)

    booking_date_choices = get_booking_date_choices()

    courts = [
        {'id': 2, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
        {'id': 1, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
        {'id': 3, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
        {'id': 4, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
        {'id': 5, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
    ]

    if request.method == 'POST':
        form = CourtBookingForm(request.POST)
        # print("Form data:", request.POST)
        if form.is_valid():
            time_slot = form.cleaned_data['time_slot']
            booking_date = form.cleaned_data['booking_date']
            court_booking = form.save(commit=False)

            updated_courts=[]
            for court in courts:
                for side in ['topleft', 'topright', 'bottomleft', 'bottomright']:
                    try:
                        booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number=court['id'], side=side)
                        court[side] = booking.name
                    except CourtBooking.DoesNotExist:
                        court[side] = side
                updated_courts.append(court)
            courts = updated_courts
            print(courts)
            
            action = request.POST.get('action')
            print(action)
            court_number, side = action.split('_')[-2:]

            try:
                user = Registration.objects.get(first_name=booker_name)
                court_booking.parent = user
                court_booking.booking_date=booking_date
                court_booking.time_slot=time_slot
                court_booking.court_number=court_number
                court_booking.side=side
                court_booking.save()
                form.save()
                return redirect(bookings)
            except Registration.DoesNotExist:
                try:
                    associate = Associate.objects.get(first_name=booker_name)
                    court_booking.associate = associate
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number=court_number
                    court_booking.side=side
                    court_booking.save()
                    return redirect(bookings)
                except Associate.DoesNotExist:
                    return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
        else:
            print("Form errors:", form.errors)
    else:
        form = CourtBookingForm()
    
    setting = get_setting(grade, membership_type)

    return render(request, 'court.html', {'form': form, 'time_slot': CourtBooking.SLOT_CHOICES, 'booking_date': booking_date_choices, 'grade': grade, 'courts': courts})




def court_booking_new_trial(request, booker_name):
    try:
        user = Registration.objects.get(first_name=booker_name)
        membership_type = user.membership_type
        grade = user.grade
    except:
        try:
            associate = Associate.objects.get(first_name=booker_name)
            membership_type = associate.associated_to.membership_type
            grade = associate.grade
        except Associate.DoesNotExist:
            return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)

    booking_date_choices = get_booking_date_choices()

    if request.method == 'POST':
        form = CourtBookingForm(request.POST)
        action = request.POST.get('action')
        if action == 'fetch':
            courts = [
                {'id': 2, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
                {'id': 1, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
                {'id': 3, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
                {'id': 4, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
                {'id': 5, 'topleft': 'Top-left', 'topright': 'Top-right', 'bottomleft': 'Bottom-left', 'bottomright': 'Bottom-right'},
            ]
            booking_date = request.POST.get('booking_date')
            time_slot = request.POST.get('time_slot')
            for court in courts:
                for side in ['topleft', 'topright', 'bottomleft', 'bottomright']:
                    try:
                        booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number=court['id'], side=side)
                        court[side] = booking.name
                    except CourtBooking.DoesNotExist:
                        court[side] = side
            return render(request, 'court.html', {'form': form, 'time_slot': CourtBooking.SLOT_CHOICES, 'booking_date': booking_date_choices, 'grade': grade, 'courts': courts})
        
        elif action.startswith('button_'):
            _, side, court_number = action.split('_')
            if form.is_valid():
                time_slot = form.cleaned_data['time_slot']
                booking_date = form.cleaned_data['booking_date']
                court_booking = form.save(commit=False)

                try:
                    user = Registration.objects.get(first_name=booker_name)
                    court_booking.parent = user
                    court_booking.booking_date=booking_date
                    court_booking.time_slot=time_slot
                    court_booking.court_number=court_number
                    court_booking.side=side
                    court_booking.save()
                    form.save()
                    return redirect(bookings)
                except Registration.DoesNotExist:
                    try:
                        associate = Associate.objects.get(first_name=booker_name)
                        court_booking.associate = associate
                        court_booking.booking_date=booking_date
                        court_booking.time_slot=time_slot
                        court_booking.court_number=court_number
                        court_booking.side=side
                        court_booking.save()
                        return redirect(bookings)
                    except Associate.DoesNotExist:
                        return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
            else:
                print("Form errors:", form.errors)
    else:
        form = CourtBookingForm()
    
    setting = get_setting(grade, membership_type)

    return render(request, 'court.html', {'form': form, 'time_slot': CourtBooking.SLOT_CHOICES, 'booking_date': booking_date_choices, 'grade': grade, 'courts': courts})

        



