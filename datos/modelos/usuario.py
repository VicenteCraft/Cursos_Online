from peewee import AutoField, BooleanField, CharField

from datos.model_base import ModelBase


class Usuario(ModelBase):
    id = AutoField()
    nombre = CharField(max_length=150, unique=True)
    password_hash = CharField(max_length=150)
    habilitado = BooleanField(default=True)

    class Meta:  # type: ignore[override]
        table_name = 'usuarios'
