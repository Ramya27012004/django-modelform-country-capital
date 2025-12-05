from django.shortcuts import render
from django.http import HttpResponse
from app.forms import *
from app.models import*
# Create your views here.
def insert_countryMF(request):
    EQCMFO=CountryMF()
    d={'EQCMFO':EQCMFO}
    if request.method=='POST':
        CMFDO=CountryMF(request.POST)
        if CMFDO.is_valid():
            CMFDO.save()
            return HttpResponse(' data is created')
        else:
            return HttpResponse('invaild')
    return render(request,'insert_countryMF.html',d)
def insert_CapitalMF(request):
    EQCAMFO=CapitalMF()
    d={'EQCAMFO':EQCAMFO}
    if request.method=='POST':
        CAMFDO=CapitalMF(request.POST)
        if CAMFDO.is_valid():
            CAMFDO.save()
            return HttpResponse(' data is created')
        else:
            return HttpResponse('invaild')
    return render(request,'insert_CapitalMF.html',d)