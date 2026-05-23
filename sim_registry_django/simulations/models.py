from django.db import models

# Create your models here.
class Simulation(models.Model):
    name = models.CharField(max_length=200)
    status = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

class Agent(models.Model):
    simulation = models.ForeignKey(Simulation, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    status = models.CharField(max_length=200)
    last_run = models.CharField(max_length=200)
    description = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

class Results(models.Model):
    simulation = models.ForeignKey(Simulation, on_delete=models.CASCADE)
    score = models.FloatField()
    output = models.CharField(max_length=200)
