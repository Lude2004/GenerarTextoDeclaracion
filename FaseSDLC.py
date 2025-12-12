#!/usr/bin/python
#-*- coding: utf-8 -*-

from enum import Enum

class FaseSDLC(Enum):
    ANALISIS = "Análisis"
    DISENO = "Diseño"
    IMPLEMENTACION = "Implementación"
    PRUEBAS = "Pruebas"
    DESPLIEGUE = "Despliegue"
    MANTENIMIENTO = "Mantenimiento"
