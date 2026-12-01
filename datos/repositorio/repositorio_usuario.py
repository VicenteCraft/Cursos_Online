from datos.modelos.usuario import Usuario

def listado_usuarios():
    return Usuario.select().order_by(Usuario.nombre)

def usuario_por_id(identificador):
    return Usuario.get_or_none(Usuario.id == identificador)

def usuario_por_nombre(nombre):
    return Usuario.get_or_none(Usuario.nombre == nombre)

def guardar_usuario(usuario):
    usuario.save()
    return usuario

