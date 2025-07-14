from django.contrib import admin
from .models import *
from .forms import *

# Register your models here.
class CourtNumber1Admin(admin.ModelAdmin):
    form = CourtNumber1AdminForm
    list_display = ('time_slot','blocked_dates')

class CourtNumber2Admin(admin.ModelAdmin):
    form = CourtNumber2AdminForm
    list_display = ('time_slot','blocked_dates')

class CourtNumber3Admin(admin.ModelAdmin):
    form = CourtNumber3AdminForm
    list_display = ('time_slot','blocked_dates')

class CourtNumber4Admin(admin.ModelAdmin):
    form = CourtNumber4AdminForm
    list_display = ('time_slot','blocked_dates')

class CourtNumber5Admin(admin.ModelAdmin):
    form = CourtNumber5AdminForm
    list_display = ('time_slot','blocked_dates')

class CourtNumber6Admin(admin.ModelAdmin):
    form = CourtNumber6AdminForm
    list_display = ('time_slot','blocked_dates')

class CourtNumber7Admin(admin.ModelAdmin):
    form = CourtNumber7AdminForm
    list_display = ('time_slot','blocked_dates')

class CourtNumber8Admin(admin.ModelAdmin):
    form = CourtNumber8AdminForm
    list_display = ('time_slot','blocked_dates')

class CourtNumber9Admin(admin.ModelAdmin):
    form = CourtNumber9AdminForm
    list_display = ('time_slot','blocked_dates')

admin.site.register(CourtNumber1, CourtNumber1Admin)
admin.site.register(CourtNumber2, CourtNumber2Admin)
admin.site.register(CourtNumber3, CourtNumber3Admin)
admin.site.register(CourtNumber4, CourtNumber4Admin)
admin.site.register(CourtNumber5, CourtNumber5Admin)
admin.site.register(CourtNumber6, CourtNumber6Admin)
admin.site.register(CourtNumber7, CourtNumber7Admin)
admin.site.register(CourtNumber8, CourtNumber8Admin)
admin.site.register(CourtNumber9, CourtNumber9Admin)