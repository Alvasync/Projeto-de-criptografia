"""
Cifra RSA - Implementação Simplificada em Python
RSA (Rivest–Shamir–Adleman) é um dos primeiros sistemas de criptografia de chave pública
e é amplamente usado para transmissão segura de dados.
"""

import random
import math


class RSACipher:
    def __init__(self):
        self.chave_publica = None
        self.chave_privada = None
        self.n = None
    
    def _eh_primo(self, num):
        """
        Verifica se um número é primo
        
        Args:
            num (int): Número a ser verificado
            
        Returns:
            bool: True se primo, False caso contrário
        """
        if num < 2:
            return False
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                return False
        return True
    
    def _gerar_primo(self, minimo=100, maximo=500):
        """
        Gera um número primo aleatório
        
        Args:
            minimo (int): Valor mínimo
            maximo (int): Valor máximo
            
        Returns:
            int: Número primo
        """
        while True:
            num = random.randint(minimo, maximo)
            if self._eh_primo(num):
                return num
    
    def _mdc(self, a, b):
        """
        Calcula o Máximo Divisor Comum usando o algoritmo de Euclides
        
        Args:
            a (int): Primeiro número
            b (int): Segundo número
            
        Returns:
            int: MDC de a e b
        """
        while b:
            a, b = b, a % b
        return a
    
    def _inverso_modular(self, e, phi):
        """
        Calcula o inverso modular usando o algoritmo de Euclides estendido
        
        Args:
            e (int): Número
            phi (int): Módulo
            
        Returns:
            int: Inverso modular de e módulo phi
        """
        def euclides_estendido(a, b):
            if a == 0:
                return b, 0, 1
            mdc, x1, y1 = euclides_estendido(b % a, a)
            x = y1 - (b // a) * x1
            y = x1
            return mdc, x, y
        
        mdc, x, _ = euclides_estendido(e, phi)
        if mdc != 1:
            return None
        return x % phi
    
    def gerar_chaves(self):
        """
        Gera um par de chaves pública e privada
        
        Returns:
            tuple: (chave_publica, chave_privada, n)
        """
        # Gerar dois números primos diferentes
        p = self._gerar_primo(100, 300)
        q = self._gerar_primo(100, 300)
        
        while p == q:
            q = self._gerar_primo(100, 300)
        
        # Calcular n e phi(n)
        self.n = p * q
        phi = (p - 1) * (q - 1)
        
        # Escolher e (chave pública)
        e = random.randint(2, phi - 1)
        while self._mdc(e, phi) != 1:
            e = random.randint(2, phi - 1)
        
        # Calcular d (chave privada)
        d = self._inverso_modular(e, phi)
        
        self.chave_publica = e
        self.chave_privada = d
        
        return (e, self.n), (d, self.n)
    
    def criptografar(self, mensagem, chave_publica=None):
        """
        Criptografa uma mensagem usando a chave pública
        
        Args:
            mensagem (str): Mensagem a ser criptografada
            chave_publica (tuple): (e, n) - se None, usa a chave gerada
            
        Returns:
            list: Lista de números criptografados
        """
        if chave_publica:
            e, n = chave_publica
        else:
            e, n = self.chave_publica, self.n
        
        # Converter cada caractere para seu valor ASCII e criptografar
        mensagem_cifrada = []
        for caractere in mensagem:
            valor = ord(caractere)
            cifrado = pow(valor, e, n)
            mensagem_cifrada.append(cifrado)
        
        return mensagem_cifrada
    
    def descriptografar(self, mensagem_cifrada, chave_privada=None):
        """
        Descriptografa uma mensagem usando a chave privada
        
        Args:
            mensagem_cifrada (list): Lista de números criptografados
            chave_privada (tuple): (d, n) - se None, usa a chave gerada
            
        Returns:
            str: Mensagem descriptografada
        """
        if chave_privada:
            d, n = chave_privada
        else:
            d, n = self.chave_privada, self.n
        
        # Descriptografar cada número e converter de volta para caractere
        mensagem_original = ''
        for numero in mensagem_cifrada:
            valor = pow(numero, d, n)
            mensagem_original += chr(valor)
        
        return mensagem_original
    
    def exibir_chaves(self):
        """
        Exibe as chaves geradas de forma formatada
        """
        print(f"Chave Pública (e, n): ({self.chave_publica}, {self.n})")
        print(f"Chave Privada (d, n): ({self.chave_privada}, {self.n})")


# Exemplo de uso
if __name__ == "__main__":
    rsa = RSACipher()
    
    print("=" * 60)
    print("CIFRA RSA - DEMONSTRAÇÃO")
    print("=" * 60)
    
    # Gerar chaves
    print("\n1. GERANDO CHAVES RSA...")
    chave_pub, chave_priv = rsa.gerar_chaves()
    
    print("\nChaves geradas com sucesso!")
    rsa.exibir_chaves()
    
    # Exemplo 1 - Mensagem curta
    print("\n" + "=" * 60)
    print("2. CRIPTOGRAFANDO MENSAGEM")
    print("=" * 60)
    
    mensagem = "OLA"
    print(f"\nMensagem Original: {mensagem}")
    
    cifrado = rsa.criptografar(mensagem)
    print(f"Mensagem Criptografada: {cifrado}")
    
    decifrado = rsa.descriptografar(cifrado)
    print(f"Mensagem Descriptografada: {decifrado}")
    
    # Exemplo 2 - Mensagem mais longa
    print("\n" + "=" * 60)
    print("3. OUTRO EXEMPLO")
    print("=" * 60)
    
    mensagem2 = "SEGREDO"
    print(f"\nMensagem Original: {mensagem2}")
    
    cifrado2 = rsa.criptografar(mensagem2)
    print(f"Mensagem Criptografada: {cifrado2}")
    
    decifrado2 = rsa.descriptografar(cifrado2)
    print(f"Mensagem Descriptografada: {decifrado2}")
    
    # Demonstrar segurança
    print("\n" + "=" * 60)
    print("4. CONCEITOS DE SEGURANÇA RSA")
    print("=" * 60)
    
    print("\nA segurança do RSA baseia-se na dificuldade de fatorar")
    print("números grandes. Com as chaves geradas:")
    print(f"- n = {rsa.n} (produto de dois primos)")
    print("- Chave pública (e) = {0}".format(rsa.chave_publica))
    print("- Chave privada (d) = {0}".format(rsa.chave_privada))
    print("\nQualquer pessoa pode criptografar com a chave pública,")
    print("mas apenas quem tem a chave privada pode descriptografar!")
    
    # Exemplo de uso com chaves diferentes
    print("\n" + "=" * 60)
    print("5. DEMONSTRAÇÃO COM NOVAS CHAVES")
    print("=" * 60)
    
    rsa2 = RSACipher()
    nova_pub, nova_priv = rsa2.gerar_chaves()
    
    print("\nNovas chaves geradas:")
    rsa2.exibir_chaves()
    
    mensagem3 = "RSA"
    print(f"\nMensagem: {mensagem3}")
    cifrado3 = rsa2.criptografar(mensagem3)
    print(f"Cifrado: {cifrado3}")
    decifrado3 = rsa2.descriptografar(cifrado3)
    print(f"Decifrado: {decifrado3}")
