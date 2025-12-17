from django.db import models

# Create your models here.
class Expense(models.Model):
    CATEGORY_CHOICES    =   { 
            'G':'groceries',
            'L':'leisure',
            'E':'electronics',
            'U':'utilities',
            'C':'clothing',
            'H':'health',
            'O':'others'
            }
    amount              =   models.DecimalField(max_digits=10,decimal_places=2)
    category            =   models.CharField(max_length=1,choices=CATEGORY_CHOICES)
    date_created        =   models.DateTimeField(auto_now_add=True)
    date_updated        =   models.DateTimeField(auto_now=True)


