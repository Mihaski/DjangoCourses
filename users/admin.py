from django.contrib import admin

from users.models import CustomUser


# Register your models here.


@admin.register(CustomUser)
class AdminCustomUser(admin.ModelAdmin):
    exclude = ('password',)
