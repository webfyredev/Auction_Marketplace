from django.shortcuts import render
from rest_framework import generics
from .serializers import AuctionSerializer
from .models import Auction
from .permissions import IsOwnerOrAdmin
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from auctions.services import check_and_complete, complete_auction
from django.utils import timezone

class AuctionListCreateView(generics.ListCreateAPIView):
    queryset = Auction.objects.select_related("owner")
    serializer_class = AuctionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
    def get_queryset(self):
        expired_auctions = Auction.objects.filter(status=Auction.Status.ACTIVE, end_time__lte=timezone.now())
        for auction in expired_auctions:
            complete_auction(auction)
        
        return Auction.objects.select_related("owner")

class AuctionRetrieveUpdateDestroyView(generics.RetrieveDestroyAPIView):
    queryset = Auction.objects.select_related("owner")
    serializer_class = AuctionSerializer
    permission_classes = [IsOwnerOrAdmin]

    def get_object(self):
        auction =  super().get_object()
        check_and_complete(auction)
        return auction