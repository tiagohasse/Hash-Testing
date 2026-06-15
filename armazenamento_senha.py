import hashlib, os, hmac
from typing import Tuple

def criar_usuario(usuario: str, senha: str) -> Tuple[str, str, str]:
    salt = os.urandom(32)
    key = hashlib.pbkdf2_hmac('sha256', senha.encode(), salt, 100000)
    return usuario, salt.hex(), key.hex()

def validar_login(senha_tentativa: str, nome_usuario: str, banco_usuarios: dict = None) -> str:
    try:
        if banco_usuarios is None:
            banco_usuarios = usuarios
        
        usuario = banco_usuarios[nome_usuario]
        salt = bytes.fromhex(usuario[1])

        new_hash = hashlib.pbkdf2_hmac('sha256', senha_tentativa.encode(), salt, 100000)

        if (hmac.compare_digest(new_hash.hex(), usuario[2])):
            return 'Login bem sucedido!'
        else:
            return 'Senha incorreta!'
    except AttributeError:
        return 'Senha em formato errado!'
    except KeyError:
        return 'Usuário não encontrado!'


usuarios = {}

usuarios['tiago'] = criar_usuario('tiago', 'teste')
usuarios['pedro'] = criar_usuario('pedro', 'teste2')

print("--- Armazenamento de Senhas ---\n")

print('Usuários criados (mostrando salt e hash salvo):')
print(usuarios)

print('\nTeste de login de tiago com senha correta:')
print(validar_login('teste', 'tiago'))

print('\nTeste de login de pedro com senha correta:')
print(validar_login('teste2', 'pedro'))

print('\nTeste de login de tiago com senha incorreta:')
print(validar_login('errado', 'tiago'))

print('\nTeste de login de pedro com senha incorreta:')
print(validar_login('errado', 'pedro'))

print('\nTeste de login de pedro com senha numérica em string:')
print(validar_login('14', 'pedro'))

print('\nTeste de login de pedro com senha numérica em inteiro:')
print(validar_login(14, 'pedro'))

print('\nTeste de login de pedro com nome de usuário errado:')
print(validar_login('teste2', 'pedrou'))