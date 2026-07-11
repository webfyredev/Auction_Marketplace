from django.shortcuts import render
from rest_framework import generics
from .serializers import AuctionSerializer
from .models import Auction
from .permissions import IsOwnerOrAdmin
from rest_framework.permissions import IsAuthenticatedOrReadOnly


class AuctionListCreateView(generics.ListCreateAPIView):
    queryset = Auction.objects.select_related("owner")
    serializer_class = AuctionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class AuctionRetrieveUpdateDestroyView(generics.RetrieveDestroyAPIView):
    queryset = Auction.objects.select_related("owner")
    serializer_class = AuctionSerializer
    permission_classes = [IsOwnerOrAdmin]