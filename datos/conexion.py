from pathlib import Path

from decouple import AutoConfig
from peewee import MySQLDatabase, SqliteDatabase


RAIZ = Path(__file__).resolve().parent.parent
config = AutoConfig(search_path=str(RAIZ))


def base_datos():
    motor = str(config('DB_MOTOR', default='sqlite')).strip().lower()
    if motor == 'mysql':
        return MySQLDatabase(
            str(config('DB_NOMBRE', default='cursos_online', cast=str)),
            host=config('DB_HOST', default='localhost', cast=str),
            port=config('DB_PUERTO', default=3306, cast=int),
            user=config('DB_USUARIO', default='root', cast=str),
            password=config('DB_PASSWORD', default='', cast=str),
            charset='utf8mb4',
        )
    if motor != 'sqlite':
        raise ValueError('DB_MOTOR debe ser sqlite o mysql.')
    nombre_archivo = str(config('DB_ARCHIVO', default='cursos_online.db'))
    archivo = Path(nombre_archivo)
    if not archivo.is_absolute():
        archivo = RAIZ / archivo
    return SqliteDatabase(str(archivo), pragmas={'foreign_keys': 1}, timeout=10)


database = base_datos()
