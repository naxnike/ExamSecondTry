from django.urls import path
from .views import BranchListView, BranchDetailView, ProcessListView, ProcessDetailView

urlpatterns = [
    path('branches/', BranchListView.as_view(), name='branch-list'),
    path('branches/<int:pk>/', BranchDetailView.as_view(), name='branch-detail'),
    path('processes/', ProcessListView.as_view(), name='process-list'),
    path('processes/<int:pk>/', ProcessDetailView.as_view(), name='process-detail'),
]