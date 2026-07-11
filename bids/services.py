from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError
from .models import Bid
from auctions.models import Auction
from auctions.services import check_and_complete

def place_bid(*, auction, bidder, amount):
    if auction.owner == bidder:
        raise ValidationError("You cannot bid on your own auction.")
    if auction.status != auction.Status.ACTIVE:
        raise ValidationError("Auction has already been completed")
    if auction.end_time <= timezone.now():
        raise ValidationError("Auction has expired")
    if amount <= auction.current_price:
        raise ValidationError("Bid must be greater than the current price.")
    
    with transaction.atomic():
        auction = (
            Auction.objects.select_for_update().select_related("owner").get(pk=auction.id)
    
        )
        auction = check_and_complete(auction)
        if auction.owner == bidder:
            raise ValidationError("You cannot bid on your own action.")
        
        if auction.status != Auction.Status.ACTIVE:
            raise ValidationError("Auction has already been completed.")

        if auction.end_time <= timezone.now():
            raise ValidationError("Auction has expired")
        
        if amount <= auction.current_price:
            raise ValidationError("Bid must be greater than the current price.")
        
        bid = Bid.objects.create(auction=auction, bidder=bidder, amount=amount)
        auction.current_price = amount
        auction.save(update_fields=["current_price"])

        return bid