from django.contrib import admin
from .models import Appointment
from .models import Register
from .models import Report


admin.site.register(Appointment)
admin.site.register(Register)
admin.site.register(Report)