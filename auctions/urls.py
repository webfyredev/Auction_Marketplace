from django.urls import path
from .views import *

urlpatterns = [
    path("", AuctionListCreateView.as_view(), name='auction-list'),
    path("<int:pk>/", AuctionRetrieveUpdateDestroyView.as_view(), name='auction-detail',)
]