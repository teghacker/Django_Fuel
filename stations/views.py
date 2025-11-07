from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from .forms import SignUpForm, LoginForm, RatingForm
from .models import FuelStation, FuelType, FuelPrice, Rating
from django.contrib.auth.decorators import login_required

def index(request):
    qs = FuelStation.objects.all()
    region = request.GET.get('region')
    district = request.GET.get('district')
    fuel = request.GET.get('fuel')
    sort = request.GET.get('sort')
    if region: qs = qs.filter(region__icontains=region)
    if district: qs = qs.filter(district__icontains=district)
    if fuel: qs = qs.filter(fuel_types__name__iexact=fuel)
    if sort == 'rating_desc':
        qs = sorted(qs, key=lambda s: (s.average_rating() or 0), reverse=True)
    return render(request,'home.html',{'stations':qs, 'fuel_list':FuelType.objects.all()})

def signup_view(request):
    if request.method=='POST':
        form=SignUpForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('index')
    else:
        form=SignUpForm()
    return render(request,'signup.html',{'form':form})

def login_view(request):
    if request.method=='POST':
        form=LoginForm(request.POST)
        if form.is_valid():
            user=authenticate(request, username=form.cleaned_data['username'], password=form.cleaned_data['password'])
            if user: 
                login(request,user); return redirect('index')
            else:
                form.add_error(None,'Invalid credentials')
    else:
        form=LoginForm()
    return render(request,'login.html',{'form':form})

def logout_view(request):
    logout(request); return redirect('index')

def station_detail(request, pk):
    station=get_object_or_404(FuelStation, pk=pk)
    if request.method=='POST' and request.user.is_authenticated:
        form=RatingForm(request.POST)
        if form.is_valid():
            Rating.objects.update_or_create(user=request.user, station=station, defaults={
                'score':form.cleaned_data['score'],
                'comment':form.cleaned_data.get('comment','')
            })
            return redirect('station_detail', pk=pk)
    else:
        form=RatingForm()
    return render(request,'station_detail.html', {'station':station, 'form':form})

@login_required
def profile(request):
    return render(request,'profile.html',{})
