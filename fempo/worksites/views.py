from django.shortcuts import render

from .models import Worksite

def index(request):

    num_worksites = Worksite.objects.all().count()

    context = {
        'num_worksites': num_worksites,
    }

    return render(request, 'index.html', context=context)