"""
Cifra de Hill - Implementação em Python
Baseada em conceitos de álgebra linear e matriz inversa

A Cifra de Hill é uma cifra de substituição polialfabética baseada em álgebra linear.
Foi inventada por Lester S. Hill em 1929.
"""

import numpy as np


class HillCipher:
    def __init__(self):
        self.alfabeto = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        self.n = len(self.alfabeto)
    
    def _texto_para_numeros(self, texto):
        """Converte texto para lista de números (A=0, B=1, ...)"""
        texto = texto.upper().replace(' ', '')
        return [self.alfabeto.index(char) for char in texto if char in self.alfabeto]
    
    def _numeros_para_texto(self, numeros):
        """Converte lista de números para texto"""
        return ''.join([self.alfabeto[num % self.n] for num in numeros])
    
    def _chave_para_matriz(self, chave, tamanho=2):
        """
        Converte uma palavra-chave em matriz
        
        Args:
            chave (str): Palavra-chave
            tamanho (int): Tamanho da matriz (2x2 ou 3x3)
            
        Returns:
            numpy.array: Matriz da chave
        """
        numeros = self._texto_para_numeros(chave)
        
        # Preencher com zeros se necessário
        elementos_necessarios = tamanho * tamanho
        while len(numeros) < elementos_necessarios:
            numeros.append(0)
        
        # Criar matriz
        numeros = numeros[:elementos_necessarios]
        matriz = np.array(numeros).reshape(tamanho, tamanho)
        
        return matriz
    
    def _determinante_mod(self, matriz):
        """Calcula o determinante módulo 26"""
        det = int(round(np.linalg.det(matriz)))
        return det % self.n
    
    def _inverso_modular(self, a, m=26):
        """
        Calcula o inverso modular de a módulo m usando o algoritmo de Euclides estendido
        """
        if a < 0:
            a = (a % m + m) % m
        
        for i in range(1, m):
            if (a * i) % m == 1:
                return i
        return None
    
    def _matriz_adjunta(self, matriz):
        """Calcula a matriz adjunta (matriz dos cofatores transposta)"""
        if matriz.shape == (2, 2):
            # Para matriz 2x2, a adjunta é mais simples
            return np.array([
                [matriz[1, 1], -matriz[0, 1]],
                [-matriz[1, 0], matriz[0, 0]]
            ])
        else:
            # Para matrizes maiores, usar a função do numpy
            return np.linalg.inv(matriz) * np.linalg.det(matriz)
    
    def _matriz_inversa_mod(self, matriz):
        """
        Calcula a matriz inversa módulo 26
        
        Args:
            matriz (numpy.array): Matriz a ser invertida
            
        Returns:
            numpy.array: Matriz inversa mod 26
        """
        det = self._determinante_mod(matriz)
        
        # Verificar se a matriz é invertível
        if det == 0:
            raise ValueError("Matriz não é invertível (determinante = 0 mod 26)")
        
        # Calcular inverso modular do determinante
        det_inv = self._inverso_modular(det, self.n)
        
        if det_inv is None:
            raise ValueError(f"Determinante {det} não tem inverso modular em mod 26")
        
        # Calcular matriz adjunta
        adj = self._matriz_adjunta(matriz)
        
        # Calcular matriz inversa: det_inv * adj (mod 26)
        matriz_inv = (det_inv * adj) % self.n
        
        return matriz_inv.astype(int)
    
    def criptografar(self, texto, chave):
        """
        Criptografa texto usando a Cifra de Hill
        
        Args:
            texto (str): Texto a ser criptografado
            chave (str): Palavra-chave (ou frase)
            
        Returns:
            dict: Dicionário com resultado e informações
        """
        # Converter texto para números
        numeros = self._texto_para_numeros(texto)
        
        # Determinar tamanho da matriz baseado no tamanho da chave
        tamanho_matriz = 2 if len(chave) <= 4 else 3
        
        # Criar matriz da chave
        matriz_chave = self._chave_para_matriz(chave, tamanho_matriz)
        
        # Preencher texto para ser múltiplo do tamanho da matriz
        while len(numeros) % tamanho_matriz != 0:
            numeros.append(0)  # Padding com 'A' (0)
        
        # Criptografar em blocos
        resultado = []
        for i in range(0, len(numeros), tamanho_matriz):
            bloco = np.array(numeros[i:i+tamanho_matriz])
            cifrado = (matriz_chave.dot(bloco)) % self.n
            resultado.extend(cifrado.tolist())
        
        texto_cifrado = self._numeros_para_texto(resultado)
        
        return {
            'texto_original': texto,
            'chave': chave,
            'matriz_chave': matriz_chave.tolist(),
            'tamanho_matriz': tamanho_matriz,
            'numeros_originais': numeros,
            'numeros_cifrados': resultado,
            'texto_cifrado': texto_cifrado
        }
    
    def descriptografar(self, texto_cifrado, chave):
        """
        Descriptografa texto usando a Cifra de Hill
        
        Args:
            texto_cifrado (str): Texto cifrado
            chave (str): Palavra-chave usada na criptografia
            
        Returns:
            dict: Dicionário com resultado e informações
        """
        # Converter texto cifrado para números
        numeros = self._texto_para_numeros(texto_cifrado)
        
        # Determinar tamanho da matriz
        tamanho_matriz = 2 if len(chave) <= 4 else 3
        
        # Criar matriz da chave
        matriz_chave = self._chave_para_matriz(chave, tamanho_matriz)
        
        # Calcular matriz inversa
        try:
            matriz_inv = self._matriz_inversa_mod(matriz_chave)
        except ValueError as e:
            return {
                'erro': str(e),
                'sucesso': False
            }
        
        # Descriptografar em blocos
        resultado = []
        for i in range(0, len(numeros), tamanho_matriz):
            bloco = np.array(numeros[i:i+tamanho_matriz])
            decifrado = (matriz_inv.dot(bloco)) % self.n
            resultado.extend(decifrado.astype(int).tolist())
        
        texto_original = self._numeros_para_texto(resultado)
        
        return {
            'texto_cifrado': texto_cifrado,
            'chave': chave,
            'matriz_chave': matriz_chave.tolist(),
            'matriz_inversa': matriz_inv.tolist(),
            'tamanho_matriz': tamanho_matriz,
            'numeros_cifrados': numeros,
            'numeros_originais': resultado,
            'texto_original': texto_original,
            'sucesso': True
        }


# Exemplo de uso
if __name__ == "__main__":
    hill = HillCipher()
    
    print("=" * 70)
    print("CIFRA DE HILL")
    print("=" * 70)
    
    print("\nA Cifra de Hill é uma cifra de substituição polialfabética")
    print("baseada em álgebra linear, usando matriz inversa.")
    
    # Exemplo 1 - Matriz 2x2
    print("\n" + "=" * 70)
    print("📝 EXEMPLO 1: Matriz 2x2")
    print("-" * 70)
    
    mensagem = "HELP"
    chave = "HILL"  # Chave de 4 letras → matriz 2x2
    
    print(f"Mensagem Original: {mensagem}")
    print(f"Chave: {chave}")
    
    # Criptografar
    resultado_cripto = hill.criptografar(mensagem, chave)
    
    print(f"\n🔢 Matriz da Chave (2x2):")
    matriz = np.array(resultado_cripto['matriz_chave'])
    print(matriz)
    
    print(f"\n🔢 Conversão:")
    print(f"Mensagem em números: {resultado_cripto['numeros_originais']}")
    print(f"Cifrado em números: {resultado_cripto['numeros_cifrados']}")
    
    print(f"\n🔒 Texto Criptografado: {resultado_cripto['texto_cifrado']}")
    
    # Descriptografar
    resultado_descripto = hill.descriptografar(
        resultado_cripto['texto_cifrado'],
        chave
    )
    
    if resultado_descripto.get('sucesso'):
        print(f"\n🔢 Matriz Inversa (mod 26):")
        matriz_inv = np.array(resultado_descripto['matriz_inversa'])
        print(matriz_inv)
        
        print(f"\n🔓 Texto Descriptografado: {resultado_descripto['texto_original']}")
    
    # Exemplo 2 - Mensagem mais longa
    print("\n" + "=" * 70)
    print("📝 EXEMPLO 2: Mensagem mais longa")
    print("-" * 70)
    
    mensagem2 = "MATHEMATICS"
    chave2 = "KEY"
    
    print(f"Mensagem: {mensagem2}")
    print(f"Chave: {chave2}")
    
    resultado2 = hill.criptografar(mensagem2, chave2)
    
    print(f"\n🔢 Matriz da Chave:")
    print(np.array(resultado2['matriz_chave']))
    
    print(f"\n🔒 Texto Criptografado: {resultado2['texto_cifrado']}")
    
    # Descriptografar
    resultado2_dec = hill.descriptografar(resultado2['texto_cifrado'], chave2)
    
    if resultado2_dec.get('sucesso'):
        print(f"🔓 Texto Descriptografado: {resultado2_dec['texto_original']}")
    
    # Exemplo 3 - Explicação
    print("\n" + "=" * 70)
    print("📚 COMO FUNCIONA A CIFRA DE HILL")
    print("=" * 70)
    
    print("\n1️⃣ Criptografia:")
    print("   - Converte a chave em uma matriz K (ex: 2x2 ou 3x3)")
    print("   - Converte o texto em vetores numéricos")
    print("   - Multiplica cada vetor pela matriz: C = K × P (mod 26)")
    
    print("\n2️⃣ Descriptografia:")
    print("   - Calcula a matriz inversa K⁻¹ (mod 26)")
    print("   - Multiplica o cifrado pela inversa: P = K⁻¹ × C (mod 26)")
    
    print("\n🔐 Segurança:")
    print("   ✅ Mais segura que César e Vigenère")
    print("   ✅ Resistente à análise de frequência")
    print("   ✅ Usa conceitos de álgebra linear")
    print("   ⚠️ Vulnerável a ataques de texto conhecido")
    
    print("\n💡 Aplicações:")
    print("   - Fundamento para cifras modernas")
    print("   - Ensino de criptografia e álgebra linear")
    print("   - Base teórica para sistemas mais complexos")
    
    print("\n" + "=" * 70)
