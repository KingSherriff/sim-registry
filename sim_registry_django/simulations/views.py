from django.shortcuts import render
from rest_framework import viewsets
from .models import Simulation, Agent, Results
from .serializers import SimulationSerializer, AgentSerializer, ResultsSerializer

# Create your views here.
class SimulationViewSet(viewsets.ModelViewSet):
    queryset = Simulation.objects.all()
    serializer_class = SimulationSerializer

class AgentViewSet(viewsets.ModelViewSet):
    queryset = Agent.objects.all()
    serializer_class = AgentSerializer

class ResultsViewSet(viewsets.ModelViewSet):
    queryset = Results.objects.all()
    serializer_class = ResultsSerializer