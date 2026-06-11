from django.db import models
from django.urls import reverse
from django.db.models import UniqueConstraint
from django.db.models.functions import Lower

class Worksite(models.Model):
    """Represents a Worksite"""
    name = models.CharField(max_length=20, unique=True, help_text='Enter Worksite name')
    contact_person = models.CharField(max_length=20, help_text='Enter contact person')
    contact_email = models.EmailField(max_length=20, help_text='Enter contact email')

    class Meta:
        ordering = ['name']
        constraints = [
            UniqueConstraint(
                Lower('name'),
                name='worksite_name_case_insensitive_unique',
                violation_error_message='Name already exists (case insensitive match)'
            )
        ]

    def get_absolute_url(self):
        """Returns to the URL to access a particular instance of Worksite"""
        return reverse('worksite-detail-view', args=[str(self.id)])
    
    def __str__(self):
        return self.name
