from rest_framework import generics
from .models import Deal
from .serializers import DealSerializer


class DealListView(generics.ListAPIView):
    serializer_class = DealSerializer

    def get_queryset(self):
        queryset = Deal.objects.all()
        process_id = self.request.query_params.get('process_id')
        if process_id:
            queryset = queryset.filter(process_id=process_id)
        return queryset


class DealDetailView(generics.RetrieveAPIView):
    queryset = Deal.objects.all()
    serializer_class = DealSerializer