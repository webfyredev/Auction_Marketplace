from rest_framework import serializers
from .models import Auction

class AuctionSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")
    class Meta:
        model = Auction
        fields = ("id", "owner", "title", "description", "starting_price", "current_price", "end_time", "status", "created_at", "updated_at")
        read_only_fields = ("current_price", "status", "created_at", "updated_at")