from django.shortcuts import render

# Create your views here.
from app.models import *
def select_multiple(request):
    QLTO=Topic.objects.all()
    QLWO=Webpage.objects.all()
    d={'QLTO':QLTO}
    if request.method=='POST':
        LST=request.POST.getlist('topic')
        print(LST)
        EWQS=Webpage.objects.none()
        for st in LST:
            EWQS=EWQS|Webpage.objects.filter(topic_name=st)
        d1={'QLWO':EWQS}
        return render(request,'display_webpage.html',d1)


    return render(request,'select_multiple.html',d)


def display_webpage(request):
    QLWO=Webpage.objects.all()
    d={'QLWO':QLWO}
    if request.method=='POST':
        LST=request.POST.getlist('Webpage')
    return render(request,'display_webpage.html',d)
