from django.db import models
from django.contrib.auth.models import User
from branches.models import Process


class Deal(models.Model):
    title = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    process = models.ForeignKey(Process, on_delete=models.CASCADE, related_name='deals')
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='deals')

    def __str__(self):
        return self.title