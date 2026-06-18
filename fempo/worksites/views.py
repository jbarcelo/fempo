from django.shortcuts import render
from .models import Worksite
from django.views import generic

def index(request):

    num_worksites = Worksite.objects.all().count()

    context = {
        'num_worksites': num_worksites,
    }

    return render(request, 'index.html', context=context)

class WorksiteListView(generic.ListView):
    model = Worksite

class WorksiteDetailView(generic.DetailView):
    model = Worksite

