from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()

class FuelType(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self): return self.name

class FuelStation(models.Model):
    name = models.CharField(max_length=200)
    region = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    address = models.CharField(max_length=300, blank=True)
    fuel_types = models.ManyToManyField(FuelType, blank=True, related_name='stations')
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    is_24h = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def average_rating(self):
        qs = self.ratings.all()
        if not qs.exists(): return None
        return round(qs.aggregate(models.Avg('score'))['score__avg'],2)
    def __str__(self): return self.name

class FuelPrice(models.Model):
    station = models.ForeignKey(FuelStation, related_name='prices', on_delete=models.CASCADE)
    fuel_type = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self): return f"{self.station.name} - {self.fuel_type}: {self.price}"

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    station = models.ForeignKey(FuelStation, related_name='ratings', on_delete=models.CASCADE)
    score = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('user','station')
    def __str__(self): return f"{self.user} -> {self.station} ({self.score})"
