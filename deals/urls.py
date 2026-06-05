from django.urls import path
from .views import DealListView, DealDetailView

urlpatterns = [
    path('deals/', DealListView.as_view(), name='deal-list'),
    path('deals/<int:pk>/', DealDetailView.as_view(), name='deal-detail'),
]