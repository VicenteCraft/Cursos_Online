"""Compatibilidad: la configuracion compartida esta en datos.model_base"""
from peewee import Model

from datos.conexion import database
class ModeloBase(Model):
    class Meta:
        database = database
