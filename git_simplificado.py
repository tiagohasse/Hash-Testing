import hashlib, hmac

def commit_simples(conteudo_arquivo: str) -> str:
    return hashlib.sha1(conteudo_arquivo.encode()).hexdigest()

def comparar_hashes(hash1: str, hash2: str) -> bool:
    if hmac.compare_digest(hash1, hash2):
        return 'Os hashes são IGUAIS!'
    else:
        return 'Os hashes são DIFERENTES!'

versao_1 = "Este é o conteúdo do arquivo de texto, versão 1."
versao_2 = "Este é o conteúdo do arquivo de texto, versão 2."

hash_v1 = commit_simples(versao_1)
hash_v2 = commit_simples(versao_2)

print("--- Git Simplificado ---")
print('\nGerando hashes:')
print('Hash 1 baseado em: "Este é o conteúdo do arquivo de texto, versão 1."')
print(f"Hash da Versão 1: {hash_v1}")
print('Hash 2 baseado em: "Este é o conteúdo do arquivo de texto, versão 2."')
print(f"Hash da Versão 2: {hash_v2}")

print('\nComparando hashes de v1 e v2:')
print(comparar_hashes(hash_v1, hash_v2))
print('\nComparando hashes de v1 e v1:')
print(comparar_hashes(hash_v1, hash_v1))
print('\nComparando hashes de v2 e v2:')
print(comparar_hashes(hash_v2, hash_v2))