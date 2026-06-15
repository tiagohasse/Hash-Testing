import hashlib

class Bloco:
    def __init__(self, dados: str, hash_anterior: str):
        self.dados = dados
        self.hash_anterior = hash_anterior
        self.hash_atual = self.gerar_hash()

    def gerar_hash(self) -> str:
        conteudo = self.dados + self.hash_anterior
        return hashlib.sha256(conteudo.encode('utf-8')).hexdigest()

def validar_blockchain(blockchain: list) -> bool:
    print("\n--- ANALISANDO A INTEGRIDADE DA BLOCKCHAIN ---")
    for i in range(len(blockchain)):
        bloco_atual = blockchain[i]
        hash_recalculado = bloco_atual.gerar_hash()
        
        print(f"Bloco {i+1}:")
        print(f"  Hash Gravado:     {bloco_atual.hash_atual}")
        print(f"  Hash Recalculado: {hash_recalculado}")

        if bloco_atual.hash_atual != hash_recalculado:
            print("  Status: FRAUDE! Dados do bloco inconsistentes com o hash.")
            return False
        
        if i > 0:
            bloco_anterior = blockchain[i-1]
            if bloco_atual.hash_anterior != bloco_anterior.hash_atual:
                print("  Status: FRAUDE! Vínculo quebrado com o bloco anterior.")
                return False
                
        print("  Status: Íntegro\n")
            
    print("====> RESULTADO FINAL: Blockchain é VÁLIDA e íntegra.")
    return True

print("--- Criando a Blockchain ---")
bloco1 = Bloco("Transação: Tiago pagou 50 moedas para Pedro", "0" * 64)
bloco2 = Bloco("Transação: Pedro pagou 20 moedas para Lucas", bloco1.hash_atual)
bloco3 = Bloco("Transação: Lucas pagou 10 moedas para Tiago", bloco2.hash_atual)

blockchain = [bloco1, bloco2, bloco3]

for i, bloco in enumerate(blockchain):
    print(f"\nBloco {i+1}:")
    print(f"  Dados: {bloco.dados}")
    print(f"  Hash Anterior: {bloco.hash_anterior}")
    print(f"  Hash Atual:    {bloco.hash_atual}")

print("\n--- Validando a Blockchain Original ---")
validar_blockchain(blockchain)

print("\n--- Simulando um Ataque: Alterando o Primeiro Bloco ---")
blockchain[0].dados = "Transação: Tiago pagou 9999 moedas para Pedro"

print("\n--- Validando a Blockchain após a adulteração ---")
validar_blockchain(blockchain)

print("\n--- Restaurando Blockchain Original ---")
blockchain[0].dados = "Transação: Tiago pagou 50 moedas para Pedro"

print("\n--- Simulando um Ataque: Quebrando o Vínculo com o Bloco Anterior ---")
blockchain[1].dados = "Transação: Pedro pagou 9999 moedas para Lucas"
print("Gerando hash novo corretamente dentro do bloco onde a alteração foi feita")
blockchain[1].hash_atual = blockchain[1].gerar_hash()

print("\n--- Validando a Blockchain após o ataque ---")
validar_blockchain(blockchain)