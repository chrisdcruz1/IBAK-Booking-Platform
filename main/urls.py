from django.urls import path
from . import views

urlpatterns = [
    path("",views.homepage, name="homepage"),
    path("register/",views.registrationpage, name="registrationpage"),
    path("coaching-registration/",views.coaching_registration, name="coaching-registration"),
    path('registration/<str:membership_type>/', views.registration, name='registration'),
    path("login/", views.login, name="login"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("plans/", views.membership_plans, name="membership-plans"),
    path("associates/", views.my_associates, name="my-associates"),
    path("bookings/", views.bookings, name="court-bookings"),
    path("coaching/", views.coaching, name="coaching"),
    path("tournament/", views.tournament, name="tournament"),
    path("profile/", views.profile, name="my-profile"),
    path("associate-profile/<str:associate_name>/", views.associate_profile, name="associate-profile"),
    path("associate-registration", views.associate_registration, name="associate-registration"),
    path("book-court/<str:booker_name>/", views.court_booking, name="book-court"),
    path("view-booking/<str:booker_name>/", views.view_booking, name="view-booking"),
    path("court-rental/",views.rentals, name="court-rental"),
    path("friends/",views.friends, name="my-friends")
]