from django.contrib import admin
from .models import FuelType, FuelStation, FuelPrice, Rating
@admin.register(FuelType)
class FuelTypeAdmin(admin.ModelAdmin):
    list_display=('name',)
@admin.register(FuelStation)
class FuelStationAdmin(admin.ModelAdmin):
    list_display=('name','region','district','is_24h')
    search_fields=('name','region','district')
    filter_horizontal=('fuel_types',)
@admin.register(FuelPrice)
class FuelPriceAdmin(admin.ModelAdmin):
    list_display=('station','fuel_type','price','updated_at')
    list_filter=('fuel_type',)
@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display=('station','user','score','created_at')
