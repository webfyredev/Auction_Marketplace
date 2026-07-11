from rest_framework import serializers
from .models import Bid
class PlaceBidSerializer(serializers.Serializer):
    amount = serializers.DecimalField(max_digits=10, decimal_places=2)

class BidSerializer(serializers.ModelSerializer):
    bidder = serializers.CharField(source="bidder.username", read_only=True)
    class Meta:
        model = Bid
        fields  = ("id", "bidder", "amount", "created_at")
