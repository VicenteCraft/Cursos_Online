import bcrypt

def generar_hash(contrasenia):
    if len(contrasenia) < 8:
        raise ValueError('La contraseña debe tener al menos 8 caracteres.')
    clave = contrasenia.encode('utf-8')[:72] 
    return bcrypt.hashpw(clave, bcrypt.gensalt()).decode('utf-8')

def verificar_contrasenia(contrasenia, hash_guardado):
    try:
        clave = contrasenia.encode('utf-8')[:72]
        return bcrypt.checkpw(clave, hash_guardado.encode('utf-8'))
    except (ValueError, TypeError):
        return False    