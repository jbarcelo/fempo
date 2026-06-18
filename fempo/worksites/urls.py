from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('worksites/', views.WorksiteListView.as_view(), name='worksites-view'),
    path('worksite/<int:pk>', views.WorksiteDetailView.as_view(), name='worksite-detail-view'),
]