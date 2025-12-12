#-*- coding: utf-8 -*-
from django.db import models

class HerramientaIA:
    def __init__(self):
        self.nombre = models.CharField()
        self.version = models.CharField()
        self.fases_asistidas = {} 


