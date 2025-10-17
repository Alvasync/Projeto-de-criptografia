"""
Cifra de Vigenère - Implementação em Python
A Cifra de Vigenère é um método de criptografia que usa uma série de diferentes
cifras de César baseadas nas letras de uma palavra-chave. É uma forma de cifra de
substituição polialfabética.
"""

class VigenereCipher:
    def __init__(self):
        self.alfabeto = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    
    def _preparar_chave(self, texto, chave):
        """
        Prepara a chave para ter o mesmo tamanho do texto
        
        Args:
            texto (str): Texto a ser processado
            chave (str): Palavra-chave
            
        Returns:
            str: Chave ajustada ao tamanho do texto
        """
        chave = chave.upper()
        chave_ajustada = ''
        indice_chave = 0
        
        for caractere in texto:
            if caractere in self.alfabeto:
                chave_ajustada += chave[indice_chave % len(chave)]
                indice_chave += 1
            else:
                chave_ajustada += caractere
        
        return chave_ajustada
    
    def criptografar(self, texto, chave):
        """
        Criptografa o texto usando a Cifra de Vigenère
        
        Args:
            texto (str): Texto a ser criptografado
            chave (str): Palavra-chave
            
        Returns:
            str: Texto criptografado
        """
        texto = texto.upper()
        chave = self._preparar_chave(texto, chave)
        resultado = ''
        
        for i, caractere in enumerate(texto):
            if caractere in self.alfabeto:
                # Posição do caractere no alfabeto
                pos_texto = self.alfabeto.index(caractere)
                # Posição da chave no alfabeto
                pos_chave = self.alfabeto.index(chave[i])
                # Nova posição após aplicar a cifra
                nova_pos = (pos_texto + pos_chave) % 26
                resultado += self.alfabeto[nova_pos]
            else:
                resultado += caractere
        
        return resultado
    
    def descriptografar(self, texto_cifrado, chave):
        """
        Descriptografa o texto usando a Cifra de Vigenère
        
        Args:
            texto_cifrado (str): Texto criptografado
            chave (str): Palavra-chave
            
        Returns:
            str: Texto original
        """
        texto_cifrado = texto_cifrado.upper()
        chave = self._preparar_chave(texto_cifrado, chave)
        resultado = ''
        
        for i, caractere in enumerate(texto_cifrado):
            if caractere in self.alfabeto:
                # Posição do caractere cifrado no alfabeto
                pos_texto = self.alfabeto.index(caractere)
                # Posição da chave no alfabeto
                pos_chave = self.alfabeto.index(chave[i])
                # Posição original antes da cifra
                pos_original = (pos_texto - pos_chave) % 26
                resultado += self.alfabeto[pos_original]
            else:
                resultado += caractere
        
        return resultado
    
    def gerar_tabela_vigenere(self):
        """
        Gera e exibe a Tabela de Vigenère (Tabula Recta)
        
        Returns:
            str: Representação da tabela
        """
        tabela = "   " + " ".join(self.alfabeto) + "\n"
        tabela += "  " + "-" * 78 + "\n"
        
        for i, letra in enumerate(self.alfabeto):
            linha = letra + " | "
            for j in range(26):
                linha += self.alfabeto[(i + j) % 26] + " "
            tabela += linha + "\n"
        
        return tabela


# Exemplo de uso
if __name__ == "__main__":
    cifra = VigenereCipher()
    
    print("=" * 60)
    print("CIFRA DE VIGENÈRE - DEMONSTRAÇÃO")
    print("=" * 60)
    
    # Exemplo 1
    texto_original = "HELLO WORLD"
    chave = "KEY"
    
    print(f"\nTexto Original: {texto_original}")
    print(f"Palavra-chave: {chave}")
    
    texto_cifrado = cifra.criptografar(texto_original, chave)
    print(f"Texto Criptografado: {texto_cifrado}")
    
    texto_decifrado = cifra.descriptografar(texto_cifrado, chave)
    print(f"Texto Descriptografado: {texto_decifrado}")
    
    # Exemplo 2
    print("\n" + "=" * 60)
    print("EXEMPLO COM MENSAGEM EM PORTUGUÊS")
    print("=" * 60)
    
    mensagem = "CRIPTOGRAFIA E SEGURANCA"
    chave_senha = "SEGREDO"
    
    print(f"\nTexto Original: {mensagem}")
    print(f"Palavra-chave: {chave_senha}")
    
    cifrado = cifra.criptografar(mensagem, chave_senha)
    print(f"Texto Criptografado: {cifrado}")
    
    decifrado = cifra.descriptografar(cifrado, chave_senha)
    print(f"Texto Descriptografado: {decifrado}")
    
    # Exemplo 3 - Comparação com César
    print("\n" + "=" * 60)
    print("COMPARAÇÃO: VIGENÈRE vs CÉSAR")
    print("=" * 60)
    
    from caesar_cipher import CaesarCipher
    
    texto = "ATTACK AT DAWN"
    print(f"\nTexto Original: {texto}")
    
    # César (chave única)
    cesar = CaesarCipher()
    cesar_cifrado = cesar.criptografar(texto, 3)
    print(f"\nCésar (chave=3): {cesar_cifrado}")
    
    # Vigenère (chave variável)
    vigenere_cifrado = cifra.criptografar(texto, "SECRET")
    print(f"Vigenère (chave='SECRET'): {vigenere_cifrado}")
    
    print("\nObservação: A Cifra de Vigenère é mais segura que César")
    print("pois usa múltiplas substituições baseadas na palavra-chave.")
    
    # Mostrar tabela (primeiras 5 linhas)
    print("\n" + "=" * 60)
    print("TABELA DE VIGENÈRE (Primeiras 5 linhas)")
    print("=" * 60)
    tabela_completa = cifra.gerar_tabela_vigenere()
    linhas = tabela_completa.split('\n')[:7]
    print('\n'.join(linhas))
