from django.contrib import admin
from .models import Client, Driver, Deal, Taxy_cat,Admin

admin.site.register(Taxy_cat)
admin.site.register(Client)
admin.site.register(Driver)
admin.site.register(Deal)
admin.site.register(Admin)


# Register your models here.
