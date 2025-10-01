from django.contrib import admin
from .models import MiniApp, MiniAppAPI, MiniAppTransaction

admin.site.register(MiniApp)
admin.site.register(MiniAppAPI)
admin.site.register(MiniAppTransaction)