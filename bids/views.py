from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from auctions.models import Auction
from .serializers import PlaceBidSerializer, BidSerializer
from .services import place_bid
from django.shortcuts import get_object_or_404

class PlaceBidView(generics.GenericAPIView):
    serializer_class = PlaceBidSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request, auction_id):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        bid = place_bid(
            auction_id=auction_id,
            bidder=request.user,
            amount = serializer.validated_data["amount"],
        )

        return Response({"message" : "Bid placed successfully.", "bid_amount" : bid.amount}, status=201)

class BidHistoryView(generics.ListAPIView):
    serializer_class = BidSerializer

    def get_queryset(self):
        auction = get_object_or_404(Auction, pk=self.kwargs["auction_id"])
        return auction.bids.select_related("bidder")