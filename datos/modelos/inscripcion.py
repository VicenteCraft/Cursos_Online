from datetime import datetime

from peewee import AutoField, CharField, DateTimeField, ForeignKeyField, IntegerField

from datos.model_base import ModelBase
from datos.modelos.curso import Curso
from datos.modelos.persona import Estudiante


class Inscripcion(ModelBase):
    id = AutoField()
    estudiante = ForeignKeyField(Estudiante, backref='inscripciones', on_delete='RESTRICT')
    curso = ForeignKeyField(Curso, backref='inscripciones', on_delete='RESTRICT')
    fecha_inscripcion = DateTimeField(default=datetime.now)
    progreso = IntegerField(default=0)
    estado = CharField(max_length=20, default='Activa')

    class Meta:  # type: ignore[override]
        table_name = 'inscripciones'
        indexes = ((('estudiante', 'curso'), True),)
