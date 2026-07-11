from django.utils import timezone
from .models import Auction

def complete_auction(auction):
    if auction.status == Auction.Status.COMPLETED:
        return auction
    if auction.end_time > timezone.now():
        return auction
    highest_bid = auction.bids.select_related("bidder").order_by("-amount").first()

    if highest_bid:
        auction.winner = highest_bid.bidder
    
    auction.status = Auction.Status.COMPLETED

    auction.save(update_fields=["winner", "status"])

    return auction

def check_and_complete(auction):
    if(auction.status == Auction.Status.ACTIVE and auction.end_time <=timezone.now()):
        return complete_auction(auction)
    return auction
    