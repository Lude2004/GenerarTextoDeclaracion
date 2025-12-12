#-*- coding: utf-8 -*-
from django.db import models
from FaseSDLC import FaseSDLC

class Fase:
    def __init__(self, nombre):
        self.nombre = nombre
        self.tareas = []


