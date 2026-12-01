from maskpass import askpass

from negocio.negocio_usuarios import (autenticar_usuario, cambiar_contrasenia, cambiar_estado_usuario, crear_usuario, listar_usuarios, modificar_usuario, usuario_por_id)
from presentacion.utilidades import mostrar_tabla, pedir_campo, pedir_id, submenu

def login_usuario():
    print('Inicia sesión con tu cuenta de admnistradcion. Escribe 0 para salir. ')
    while True:
        nombre = input('Usuario: ').strip()
        if nombre == '0':
            return None
        usuario = autenticar_usuario(nombre, askpass('Contraseña: '))
        if usuario:
            print(f'\nBienvenido, {usuario.nombre}.')
            return usuario
        print('Usuario o contraseña incorrectos. Intenta nuevamente.\n')

def presentar_cambio_contrasenia(usuario):
    actual = askpass('Contraseña actual: ')
    nueva = askpass('Nueva contraseña (minimo 8 caracteres): ')
    if nueva != askpass('Repite la nueva conseña: '):
        raise ValueError('Las contraseñas no coinciden.')
    cambiar_contrasenia(usuario, actual, nueva)
    print('Contraseña actualizada. ')

def mostrar_usuarios():
    mostrar_tabla(['ID', 'Usuario', 'Habilitado'], [
        [u.id, u.nombre, 'Si' if u.habilitado else 'No'] for u in listar_usuarios()
    ])

def presentar_creacion():
    nombre = pedir_campo('Nombre de usuario: ')
    contrasenia = askpass('Contraseña (minimo 8 caracteres): ')
    if contrasenia != askpass('Repite la contraseña: '):
        raise ValueError('Las contraseñas no coinciden.')
    usuario = crear_usuario(nombre, contrasenia)
    print(f'Usuario {usuario.nombre} creado con ID {usuario.id} ')

def presentar_modificacion():
    mostrar_usuarios()
    usuario = usuario_por_id(pedir_id())
    if usuario is None:
        raise ValueError('Usuario no encontrado.')
    nombre = pedir_campo(f'Nombre de usuario', usuario.nombre)
    contrasenia = askpass('Nueva contraseña (enter para conservar): ')
    modificar_usuario(usuario.id, nombre, contrasenia or None)
    print('Usuario actualizado. ')

def presentar_estado():
    mostrar_usuarios()
    usuario = cambiar_estado_usuario(pedir_id())
    estado = 'habilitado' if usuario.habilitado else 'deshabilitado'
    print(f'Usuario {usuario.nombre} {estado}. ')

def menu_usuarios():
    submenu('Usuarios', {
       '1': ('Listar usuarios', mostrar_usuarios),
       '2': ('Crear usuario', presentar_creacion),
       '3': ('Modificar usuario', presentar_modificacion),
       '4': ('Habilitar / deshabilitar usuario', presentar_estado),  
    })