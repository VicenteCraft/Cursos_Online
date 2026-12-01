from auxiliares.seguridad import generar_hash, verificar_contrasenia
from auxiliares.validaciones import texto_obligatorio
from datos.modelos.usuario import Usuario
from datos.repositorio.repositorio_usuario import (
    guardar_usuario, listado_usuarios, usuario_por_id, usuario_por_nombre
)


def autenticar_usuario(nombre, contrasenia):
    usuario = usuario_por_nombre(nombre.strip())
    if usuario and usuario.habilitado and verificar_contrasenia(contrasenia, usuario.password_hash):
        return usuario
    return None

def crear_usuario(nombre, contrasenia):
    nombre = texto_obligatorio(nombre, 'usuario')
    if usuario_por_nombre(nombre):
        raise ValueError('El nombre de usuario ya existe.')
    usuario = Usuario(nombre=nombre, password_hash=generar_hash(contrasenia))
    return guardar_usuario(usuario)

def listar_usuarios():
    return listado_usuarios()

def modificar_usuario(identificador, nombre, contrasenia=None):
    usuario = usuario_por_id(identificador)
    if not usuario:
        raise ValueError('Usuario no encontrado.')
    nombre = texto_obligatorio(nombre, 'usuario')
    otro = usuario_por_nombre(nombre)
    if otro and otro.id != usuario.id:
        raise ValueError('El nombre de usuario ya existe.')
    usuario.nombre = nombre
    if contrasenia:
        usuario.password_hash = generar_hash(contrasenia)
    return guardar_usuario(usuario)

def cambiar_estado_usuario(identificador):
    usuario = usuario_por_id(identificador)
    if usuario is None:
        raise ValueError('Usuario no encontrado.')
    usuario.habilitado = not usuario.habilitado
    return guardar_usuario(usuario)

def cambiar_contrasenia(usuario, actual, nueva):
    if not verificar_contrasenia(actual, usuario.password_hash):
        raise ValueError('La contraseña actual es incorrecta.')
    usuario.password_hash = generar_hash(nueva)
    return guardar_usuario(usuario)                                      


