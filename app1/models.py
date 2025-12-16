from django.db import models

# Create your models here.
class emp(models.Model):
    emp_name = models.CharField(max_length=50)
    emp_id = models.IntegerField(unique=True)
    emp_mob = models.IntegerField()
    emp_email = models.EmailField(unique=True)