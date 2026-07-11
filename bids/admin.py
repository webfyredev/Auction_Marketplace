from django.contrib import admin
from .models import Bid

@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
    list_display = ["auction", "bidder", "amount"]
    list_filter = ("amount",)
    search_fields = ("auction", "amount")