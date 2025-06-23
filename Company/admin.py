from django.contrib import admin

import Company
from Company.models import *

# Register your models here.

admin.site.register(Department)
admin.site.register(Employee)
admin.site.register(Letter)
