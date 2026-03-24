from django.shortcuts import render, redirect
from .forms import *
from django.http import Http404, HttpResponse
from django.core.exceptions import ObjectDoesNotExist
from setting.models import *
from django.db.models import Q, F, Value, CharField
from django.utils import timezone
from datetime import time, datetime
from calendar import month_abbr, month_name
from django.core.exceptions import ValidationError
from django.http import HttpResponse
import pytz


def _month_label_to_num(label):
    """Match labels from Registration.frequency_choices (month_abbr or month_name)."""
    label = (label or '').strip()
    if not label:
        return None
    low = label.lower()
    for i in range(1, 13):
        if month_abbr[i].lower() == low:
            return i
    for i in range(1, 13):
        if month_name[i].lower() == low:
            return i
    return None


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
            # registration.frequency = frequency_choices(registration.payment_period)
            # print("registration.frequency :",registration.frequency)
            registration.save()
            return redirect(homepage)
        else:
            print("Form errors:", form.errors)           
    else:
        form = RegistrationForm()
    return render(request, 'registration.html', {'form': form, 'membership_type': membership_type,'NATIONALITY_CHOICES': Registration.NATIONALITY_CHOICES, 
                                                 'AREA_CHOICES': Registration.AREA_CHOICES, 'GENDER_CHOICES': Registration.GENDER_CHOICES, 
                                                 'BLOOD_CHOICES': Registration.BLOOD_CHOICES, 'PERIOD_CHOICES': Registration.PERIOD_CHOICES, 
                                                 })

def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            try:
                user = Registration.objects.get(username=username, password=password)
                request.session['user_id'] = user.id
                return redirect('dashboard')
            except Registration.DoesNotExist:
                return render(request, 'auth-login.html', {'error': 'Invalid username or password'})
    else:
        form = LoginForm()
    return render(request, "auth-login.html", {'form':form})

def dashboard(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
####################################################################update status logic###################################################################
        # Frequency check matches Registration.frequency_choices (abbrev or full month names, ranges with wrap)
        frequency = (user.frequency or '').strip()
        current_month = timezone.now().date().month
        is_active = False
        if frequency:
            if '-' in frequency:
                parts = frequency.split('-', 1)
                start = _month_label_to_num(parts[0])
                end = _month_label_to_num(parts[1])
                if start and end:
                    if start <= end:
                        is_active = start <= current_month <= end
                    else:
                        is_active = current_month >= start or current_month <= end
            else:
                m = _month_label_to_num(frequency)
                if m:
                    is_active = current_month == m
        user.status = 'Active' if is_active else 'Inactive'
        user.save(update_fields=['status'])
        print(f"Current month: {current_month}, Frequency: '{frequency}', Set status to: {user.status}")
        
        associates = Associate.objects.filter(associated_to=user)
        associate_count = associates.count()
        name = user.first_name + ' ' + user.last_name
        membership_type = user.membership_type
        status = user.status
        grade = user.grade
        info = {'name': name,'associate_count': associate_count, 'membership_type': membership_type, 'status': status, 'grade': grade}
        return render(request, 'index.html', info )
    else:
        return redirect('login')

def membership_plans(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)
        associate_count = associates.count()
        name = user.first_name + ' ' + user.last_name
        membership_type = user.membership_type
        status = user.status
        grade = user.grade
        info = {'name': name,'associate_count': associate_count, 'membership_type': membership_type, 'status': status, 'grade': grade}
        return render(request, "membership-plans.html", info)
    else:
        return redirect('login')

def my_associates(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)
        associate_count = associates.count()
        name = user.first_name + ' ' + user.last_name
        membership_type = user.membership_type
        status = user.status
        grade = user.grade
        info = {'name': name,'associate_count': associate_count, 'membership_type': membership_type, 'status': status, 'grade': grade, 'associates': associates}
        return render(request, "my-associates.html", info)
    else:
        return redirect('login')

def rentals(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)
        associate_count = associates.count()
        name = user.first_name + ' ' + user.last_name
        membership_type = user.membership_type
        status = user.status
        grade = user.grade
        info = {'name': name,'associate_count': associate_count, 'membership_type': membership_type, 'status': status, 'grade': grade}
        return render(request, "court-rental2.html", info)
    else:
        return redirect('login')

def friends(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)
        associate_count = associates.count()
        name = user.first_name + ' ' + user.last_name
        membership_type = user.membership_type
        status = user.status
        grade = user.grade
        info = {'name': name,'associate_count': associate_count, 'membership_type': membership_type, 'status': status, 'grade': grade}
        return render(request, "my-friends.html", info)
    else:
        return redirect('login')

def bookings(request):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)   
        associate_count = associates.count()
        name = user.first_name + ' ' + user.last_name
        membership_type = user.membership_type
        status = user.status
        grade = user.grade
        info = {'name': name,'associate_count': associate_count, 'membership_type': membership_type, 'status': status, 'grade': grade, 'associates': associates}
        return render(request, "court-bookings.html", info)
    else:
        return redirect('login')

def get_booking_date_choices():
    today = timezone.now().date()
    tomorrow = today + timezone.timedelta(days=1)
    day_after_tomorrow = today + timezone.timedelta(days=2)
    two_days_after_tomorrow = today + timezone.timedelta(days=3)

    return [
        (today.strftime('%d-%m-%Y'), today.strftime('%d-%m-%Y')),
        (tomorrow.strftime('%d-%m-%Y'), tomorrow.strftime('%d-%m-%Y')),
        (day_after_tomorrow.strftime('%d-%m-%Y'), day_after_tomorrow.strftime('%d-%m-%Y')),
        (two_days_after_tomorrow.strftime('%d-%m-%Y'), two_days_after_tomorrow.strftime('%d-%m-%Y')),
    ]

def get_setting(grade, membership_type):
    try:
        setting = Setting.objects.get(grade=grade, membership_types__name=membership_type)
        return setting
    except Setting.DoesNotExist:
        return None

def validate_booking_time(booking_time, booking_date):
    DAY_NAMES = {
        0: 'Monday',
        1: 'Tuesday',
        2: 'Wednesday',
        3: 'Thursday',
        4: 'Friday',
        5: 'Saturday',
        6: 'Sunday',
    }
    try:
        restriction = BookingRestriction.objects.first()
        if not restriction:
            raise ValidationError("Booking restrictions are not set.")

        start_time = restriction.start_time
        end_time = restriction.end_time
        restricted_days = [int(day) for day in restriction.restricted_days]

        if not (start_time <= booking_time <= end_time):
            raise ValidationError(f"Bookings are only allowed between {start_time} and {end_time}.")

        if restricted_days and booking_date.weekday() in restricted_days:
            restricted_day_names = [DAY_NAMES[day] for day in restricted_days]
            raise ValidationError(f"Bookings are not allowed on restricted days: {', '.join(restricted_day_names)}.")
    except BookingRestriction.DoesNotExist:
        raise ValidationError("Booking restrictions are not set.")


def court_booking(request, booker_name):
    if 'user_id' not in request.session:
        return redirect('login')

    user_id = request.session['user_id']
    user = Registration.objects.get(id=user_id)
    associates = Associate.objects.filter(associated_to=user)
    associate_count = associates.count()
    name = f"{user.first_name} {user.last_name}"
    membership_type = user.membership_type
    status = user.status
    grade = user.grade

    # Try to resolve booker as user or associate
    booker = None
    is_associate = False
    try:
        first_name, last_name = booker_name.split()
        booker = Registration.objects.get(first_name=first_name, last_name=last_name)
    except Registration.DoesNotExist:
        try:
            booker = Associate.objects.get(first_name=first_name, last_name=last_name)
            is_associate = True
            membership_type = booker.associated_to.membership_type
            grade = booker.grade
        except Associate.DoesNotExist:
            return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)

    ist = pytz.timezone('Asia/Kolkata')
    current_time = datetime.now(ist).time()
    current_date = datetime.now(ist).date()

    try:
        validate_booking_time(current_time, current_date)
    except ValidationError as e:
        return HttpResponse(str(e), status=400)

    booking_date_choices = get_booking_date_choices()
    setting = get_setting(grade, membership_type)

    accessible_courts_ids = []
    selected_court = None
    booking_names_by_court = {}

    if request.method == 'POST':
        action = request.POST.get('action')
        form = CourtBookingForm(request.POST)
        if form.is_valid():
            booking_date = form.cleaned_data.get('booking_date')
            time_slot = form.cleaned_data.get('time_slot')
            court_booking = form.save(commit=False)
            print("court_booking :",court_booking)

            if is_associate:
                court_booking.associate = booker
                print("court_booking :",court_booking)
            else:
                court_booking.parent = booker
                print("court_booking :",court_booking)

            if setting:
                accessible_courts_ids = setting.get_accessible_courts_ids(grade, membership_type, booking_date, time_slot)
            print("Accessible courts:", accessible_courts_ids)

            if court_booking.check_existing_booking():
                return HttpResponse("User can only book once a day or on alternate days.", status=400)

            if booking_date and time_slot and accessible_courts_ids:
                for court_num in accessible_courts_ids:
                    booking = CourtBooking.objects.filter(
                        booking_date=booking_date,
                        time_slot=time_slot,
                        court_number=str(court_num)
                    )
                    names=[]
                    for x in booking:
                        name = None
                        if hasattr(x, "parent") and x.parent:
                            first = getattr(x.parent, "first_name", "")
                            last = getattr(x.parent, "last_name", "")
                            name = f"{first} {last}".strip()
                        elif hasattr(x, "associate") and x.associate:
                            first = getattr(x.associate, "first_name", "")
                            last = getattr(x.associate, "last_name", "")
                            name = f"{first} {last}".strip()
                        if name:
                            names.append(name)
                    while len(names) < 4:
                        names.append("Available")
                    booking_names_by_court[str(court_num)] = names
                    
            print("Booking names by court:", booking_names_by_court)
            
            if action == 'select_court':
                selected_court = request.POST.get('court_number')
                court_booking.court_number = selected_court
                try:
                    court_booking.save()
                    return redirect(bookings)
                except ValidationError as e:
                    return HttpResponse(str(e), status=400)
        else:
            print("Form errors:", form.errors)
    else:
        form = CourtBookingForm()

    return render(request, 'court copy 3.html', {
        'form': form,
        'time_slot': CourtBooking.SLOT_CHOICES,
        'booking_date': booking_date_choices,
        'grade': grade,
        'name': name,
        'associate_count': associate_count,
        'membership_type': membership_type,
        'status': status,
        'accessible_courts_ids': accessible_courts_ids,
        'booking_names_by_court': booking_names_by_court, 
    })

def view_booking(request, booker_name):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)   
        associate_count = associates.count()
        name = user.first_name + ' ' + user.last_name
        membership_type = user.membership_type
        status = user.status
        grade = user.grade
        bookings = CourtBooking.objects.filter(
            Q(parent__first_name=booker_name.split()[0], parent__last_name=booker_name.split()[1]) |
            Q(associate__first_name=booker_name.split()[0], associate__last_name=booker_name.split()[1])
        )
        return render(request, 'view-bookings.html', {'bookings': bookings, 'name': name, 'associate_count': associate_count, 'membership_type': membership_type, 'status': status, 'grade': grade})
    else:
        return redirect('login')
    
def coaching(request):
    return render(request, "blank-pages.html")

def coaching_registration(request):
    return render(request, "coaching-registration.html")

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
    return render(request, "associate-registration.html", {'form': form, 'BLOOD_CHOICES': Associate.BLOOD_CHOICES,'RELATIONSHIP_CHOICES': Associate.RELATIONSHIP_CHOICES})





def court_booking_old(request, booker_name):
    if 'user_id' in request.session:
        user_id = request.session['user_id']
        user = Registration.objects.get(id=user_id)
        associates = Associate.objects.filter(associated_to=user)   
        associate_count = associates.count()
        name = user.first_name + ' ' + user.last_name
        membership_type = user.membership_type
        status = user.status
        grade = user.grade
        print(Setting.objects.get(grade=grade, membership_types__name=membership_type))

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

        ist = pytz.timezone('Asia/Kolkata')
        current_time = datetime.now(ist).time()
        current_date = datetime.now(ist).date()

        try:
            validate_booking_time(current_time, current_date)
        except ValidationError as e:
            return HttpResponse(str(e), status=400)
            
        # info = CourtBooking.objects.all()
        booking_date_choices = get_booking_date_choices()

        court_sides = ['Top-left', 'Top-right', 'Bottom-left', 'Bottom-right']
        courts = {}
        for court_number in range(1, 10):
            for side in court_sides:
                courts[f'court{court_number}_{side.lower().replace("-", "")}'] = side

        if request.method == 'POST':
            form = CourtBookingForm(request.POST)
            if form.is_valid():
                time_slot = form.cleaned_data['time_slot']
                booking_date = form.cleaned_data['booking_date']
                court_booking = form.save(commit=False)

                for court_number in range(1, 10):
                    for side in court_sides:
                        try:
                            booking = CourtBooking.objects.get(booking_date=booking_date, time_slot=time_slot, court_number=str(court_number), side=side)
                            courts[f'court{court_number}_{side.lower().replace("-", "")}'] = booking.name
                        except CourtBooking.DoesNotExist:
                            courts[f'court{court_number}_{side.lower().replace("-", "")}'] = side
                
                action = request.POST.get('action')

                court_mapping = {}
                for court_number in range(1, 10):
                    for side in court_sides:
                        key = 'button_' + side.lower().replace("-", "") + '_' + str(court_number)
                        court_mapping[key] = (str(court_number), side)

                if action in court_mapping:
                    court_number, side = court_mapping[action]
                    try:
                        first_name, last_name = booker_name.split()
                        user = Registration.objects.get(first_name=first_name, last_name=last_name)
                        court_booking.parent = user
                    except Registration.DoesNotExist:
                        try:
                            associate = Associate.objects.get(first_name=first_name, last_name=last_name)
                            court_booking.associate = associate
                        except Associate.DoesNotExist:
                            print("Error: booker_name is neither a user nor an associate")
                            return HttpResponse("Error: booker_name is neither a user nor an associate", status=400)
                    
                    court_booking.booking_date = booking_date
                    court_booking.time_slot = time_slot
                    court_booking.court_number = court_number
                    court_booking.side = side

                    if court_booking.check_existing_booking():
                        return HttpResponse("User can only book once a day or on alternate days.", status=400)
                    else:
                        court_booking.save()
                    
                    if action.startswith('button_topleft_') or action.startswith(f'button_topright_') or action.startswith(f'button_bottomleft_') or action.startswith(f'button_bottomright_'):
                        form.save()
                    
                    return redirect(bookings)
                
                setting = get_setting(grade, membership_type)
                accessible_courts_ids = setting.get_accessible_courts_ids(grade, membership_type, booking_date, time_slot)
                print("Accessible courts:", accessible_courts_ids)

                all_courts = [
                    {'id': 1, 'topleft': courts['court1_topleft'], 'topright': courts['court1_topright'], 'bottomleft': courts['court1_bottomleft'], 'bottomright': courts['court1_bottomright']},
                    {'id': 2, 'topleft': courts['court2_topleft'], 'topright': courts['court2_topright'], 'bottomleft': courts['court2_bottomleft'], 'bottomright': courts['court2_bottomright']},
                    {'id': 3, 'topleft': courts['court3_topleft'], 'topright': courts['court3_topright'], 'bottomleft': courts['court3_bottomleft'], 'bottomright': courts['court3_bottomright']},
                    {'id': 4, 'topleft': courts['court4_topleft'], 'topright': courts['court4_topright'], 'bottomleft': courts['court4_bottomleft'], 'bottomright': courts['court4_bottomright']},
                    {'id': 5, 'topleft': courts['court5_topleft'], 'topright': courts['court5_topright'], 'bottomleft': courts['court5_bottomleft'], 'bottomright': courts['court5_bottomright']},
                    {'id': 6, 'topleft': courts['court6_topleft'], 'topright': courts['court6_topright'], 'bottomleft': courts['court6_bottomleft'], 'bottomright': courts['court6_bottomright']},
                    {'id': 7, 'topleft': courts['court7_topleft'], 'topright': courts['court7_topright'], 'bottomleft': courts['court7_bottomleft'], 'bottomright': courts['court7_bottomright']},
                    {'id': 8, 'topleft': courts['court8_topleft'], 'topright': courts['court8_topright'], 'bottomleft': courts['court8_bottomleft'], 'bottomright': courts['court8_bottomright']},
                    {'id': 9, 'topleft': courts['court9_topleft'], 'topright': courts['court9_topright'], 'bottomleft': courts['court9_bottomleft'], 'bottomright': courts['court9_bottomright']},
                ]

                courts = [court for court in all_courts if court['id'] in accessible_courts_ids]

                return render(request, 'court copy 2.html', {'form': form, 'time_slot': CourtBooking.SLOT_CHOICES, 'booking_date': booking_date_choices, 'grade': grade, 'courts': courts, 
                                                      'name': name, 'associate_count': associate_count, 'membership_type': membership_type, 'status': status})
            else:
                print("Form errors:", form.errors)
        else:
            form = CourtBookingForm()

        booking_date = request.GET.get('booking_date')
        time_slot = request.GET.get('time_slot')
        setting = get_setting(grade, membership_type)
        accessible_courts_ids = setting.get_accessible_courts_ids(grade, membership_type, booking_date, time_slot)
        print("Accessible courts:", accessible_courts_ids)

        all_courts = [
            {'id': 1, 'topleft': courts['court1_topleft'], 'topright': courts['court1_topright'], 'bottomleft': courts['court1_bottomleft'], 'bottomright': courts['court1_bottomright']},
            {'id': 2, 'topleft': courts['court2_topleft'], 'topright': courts['court2_topright'], 'bottomleft': courts['court2_bottomleft'], 'bottomright': courts['court2_bottomright']},
            {'id': 3, 'topleft': courts['court3_topleft'], 'topright': courts['court3_topright'], 'bottomleft': courts['court3_bottomleft'], 'bottomright': courts['court3_bottomright']},
            {'id': 4, 'topleft': courts['court4_topleft'], 'topright': courts['court4_topright'], 'bottomleft': courts['court4_bottomleft'], 'bottomright': courts['court4_bottomright']},
            {'id': 5, 'topleft': courts['court5_topleft'], 'topright': courts['court5_topright'], 'bottomleft': courts['court5_bottomleft'], 'bottomright': courts['court5_bottomright']},
            {'id': 6, 'topleft': courts['court6_topleft'], 'topright': courts['court6_topright'], 'bottomleft': courts['court6_bottomleft'], 'bottomright': courts['court6_bottomright']},
            {'id': 7, 'topleft': courts['court7_topleft'], 'topright': courts['court7_topright'], 'bottomleft': courts['court7_bottomleft'], 'bottomright': courts['court7_bottomright']},
            {'id': 8, 'topleft': courts['court8_topleft'], 'topright': courts['court8_topright'], 'bottomleft': courts['court8_bottomleft'], 'bottomright': courts['court8_bottomright']},
            {'id': 9, 'topleft': courts['court9_topleft'], 'topright': courts['court9_topright'], 'bottomleft': courts['court9_bottomleft'], 'bottomright': courts['court9_bottomright']},
        ]
        courts = [court for court in all_courts if court['id'] in accessible_courts_ids]

        print(Setting.objects.get(grade=grade, membership_types__name=membership_type))
        return render(request, 'court copy 2.html', {'form': form, 'time_slot': CourtBooking.SLOT_CHOICES, 'booking_date': booking_date_choices, 'grade': grade, 'courts': courts, 
                                              'name': name,'associate_count': associate_count, 'membership_type': membership_type, 'status': status})
    else:
        return redirect('login')



