"""
Cifra de César - Implementação em Python
A Cifra de César é um dos métodos de criptografia mais simples e antigos.
É uma cifra de substituição onde cada letra é substituída por outra letra
que está um número fixo de posições adiante no alfabeto.
"""

class CaesarCipher:
    def __init__(self):
        self.alfabeto = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    
    def criptografar(self, texto, chave):
        """
        Criptografa o texto usando a Cifra de César
        
        Args:
            texto (str): Texto a ser criptografado
            chave (int): Número de posições para deslocar
            
        Returns:
            str: Texto criptografado
        """
        texto = texto.upper()
        resultado = ''
        
        for caractere in texto:
            if caractere in self.alfabeto:
                posicao_atual = self.alfabeto.index(caractere)
                nova_posicao = (posicao_atual + chave) % 26
                resultado += self.alfabeto[nova_posicao]
            else:
                resultado += caractere
        
        return resultado
    
    def descriptografar(self, texto_cifrado, chave):
        """
        Descriptografa o texto usando a Cifra de César
        
        Args:
            texto_cifrado (str): Texto criptografado
            chave (int): Número de posições para deslocar
            
        Returns:
            str: Texto original
        """
        return self.criptografar(texto_cifrado, -chave)
    
    def ataque_forca_bruta(self, texto_cifrado):
        """
        Tenta quebrar a cifra testando todas as chaves possíveis
        
        Args:
            texto_cifrado (str): Texto criptografado
            
        Returns:
            list: Lista com todas as possíveis descriptografias
        """
        resultados = []
        for chave in range(26):
            texto_decifrado = self.descriptografar(texto_cifrado, chave)
            resultados.append(f"Chave {chave}: {texto_decifrado}")
        
        return resultados


# Exemplo de uso
if __name__ == "__main__":
    cifra = CaesarCipher()
    
    print("=" * 60)
    print("CIFRA DE CÉSAR - DEMONSTRAÇÃO")
    print("=" * 60)
    
    # Exemplo 1
    texto_original = "HELLO WORLD"
    chave = 3
    
    print(f"\nTexto Original: {texto_original}")
    print(f"Chave: {chave}")
    
    texto_cifrado = cifra.criptografar(texto_original, chave)
    print(f"Texto Criptografado: {texto_cifrado}")
    
    texto_decifrado = cifra.descriptografar(texto_cifrado, chave)
    print(f"Texto Descriptografado: {texto_decifrado}")
    
    # Exemplo 2
    print("\n" + "=" * 60)
    print("EXEMPLO COM MENSAGEM EM PORTUGUÊS")
    print("=" * 60)
    
    mensagem = "CRIPTOGRAFIA E IMPORTANTE"
    chave = 5
    
    print(f"\nTexto Original: {mensagem}")
    print(f"Chave: {chave}")
    
    cifrado = cifra.criptografar(mensagem, chave)
    print(f"Texto Criptografado: {cifrado}")
    
    decifrado = cifra.descriptografar(cifrado, chave)
    print(f"Texto Descriptografado: {decifrado}")
    
    # Demonstração de ataque de força bruta
    print("\n" + "=" * 60)
    print("ATAQUE DE FORÇA BRUTA")
    print("=" * 60)
    print(f"\nTentando quebrar: {cifrado}")
    print("\nPossíveis descriptografias:")
    
    resultados = cifra.ataque_forca_bruta(cifrado)
    for resultado in resultados[:10]:  # Mostra apenas as primeiras 10
        print(resultado)
