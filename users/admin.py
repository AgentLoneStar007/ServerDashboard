# Imports
from django.contrib import admin
from .models import User

# Create the data fields to be displayed on the page
class UserAdmin(admin.ModelAdmin):
    list_display: tuple = ("first_name", "last_name", "username")

# Register the user's database as being admin-page-controllable
admin.site.register(User, UserAdmin)
