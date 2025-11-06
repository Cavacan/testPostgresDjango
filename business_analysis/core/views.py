# core/views.py
from django.shortcuts import render
from .models import OperationalData

def data_list(request):
    data = OperationalData.objects.all().order_by('-entry_date')
    
    context = {
        'operational_data': data
    }
    return render(request, 'core/data_list.html', context)