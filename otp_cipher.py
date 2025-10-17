"""
OTP - One Time Pad (Cifra de Uso Único)
Implementação em Python usando XOR

A OTP é um algoritmo de criptografia baseado em uma função XOR (OU exclusivo).
É considerada teoricamente inquebrável quando usada corretamente.
"""

import random


class OTPCipher:
    def __init__(self):
        pass
    
    def _texto_para_binario(self, texto):
        """
        Converte texto para binário
        
        Args:
            texto (str): Texto a ser convertido
            
        Returns:
            str: Representação binária
        """
        return ''.join(format(ord(char), '08b') for char in texto)
    
    def _binario_para_texto(self, binario):
        """
        Converte binário para texto
        
        Args:
            binario (str): String binária
            
        Returns:
            str: Texto decodificado
        """
        # Dividir em grupos de 8 bits
        chars = []
        for i in range(0, len(binario), 8):
            byte = binario[i:i+8]
            if len(byte) == 8:
                chars.append(chr(int(byte, 2)))
        return ''.join(chars)
    
    def _decimal_para_binario(self, decimal):
        """
        Converte decimal para binário (8 bits)
        
        Args:
            decimal (int): Número decimal
            
        Returns:
            str: String binária de 8 bits
        """
        return format(decimal, '08b')
    
    def _binario_para_decimal(self, binario):
        """
        Converte binário para decimal
        
        Args:
            binario (str): String binária
            
        Returns:
            int: Número decimal
        """
        return int(binario, 2)
    
    def _xor_binario(self, bin1, bin2):
        """
        Realiza operação XOR entre duas strings binárias
        
        Args:
            bin1 (str): Primeira string binária
            bin2 (str): Segunda string binária
            
        Returns:
            str: Resultado do XOR
        """
        # Garantir que ambas tenham o mesmo tamanho
        max_len = max(len(bin1), len(bin2))
        bin1 = bin1.zfill(max_len)
        bin2 = bin2.zfill(max_len)
        
        resultado = ''
        for b1, b2 in zip(bin1, bin2):
            resultado += '1' if b1 != b2 else '0'
        
        return resultado
    
    def gerar_chave(self, tamanho):
        """
        Gera uma chave aleatória para OTP
        
        Args:
            tamanho (int): Tamanho da chave (mesmo tamanho da mensagem)
            
        Returns:
            str: Chave gerada
        """
        # Gerar caracteres aleatórios ASCII imprimíveis (32-126)
        chave = ''.join(chr(random.randint(32, 126)) for _ in range(tamanho))
        return chave
    
    def criptografar(self, texto, chave):
        """
        Criptografa texto usando OTP com XOR
        
        Args:
            texto (str): Texto a ser criptografado
            chave (str): Chave (deve ter o mesmo tamanho do texto)
            
        Returns:
            dict: Dicionário com resultado e informações
        """
        if len(chave) < len(texto):
            raise ValueError("A chave deve ter pelo menos o mesmo tamanho da mensagem!")
        
        # Ajustar chave ao tamanho do texto
        chave = chave[:len(texto)]
        
        # Converter para binário
        texto_bin = self._texto_para_binario(texto)
        chave_bin = self._texto_para_binario(chave)

        # Aplicar XOR
        cifrado_bin = self._xor_binario(texto_bin, chave_bin)

        # Converter resultado binário para decimal (base 10) e lista de binários
        cifrado_decimal = []
        cifrado_binario_lista = []
        detalhes_xor = []
        for i in range(0, len(cifrado_bin), 8):
            byte_texto = texto_bin[i:i+8]
            byte_chave = chave_bin[i:i+8]
            byte_cifrado = cifrado_bin[i:i+8]
            letra = texto[i//8] if i//8 < len(texto) else ''
            chave_letra = chave[i//8] if i//8 < len(chave) else ''
            decimal = self._binario_para_decimal(byte_cifrado)
            cifrado_decimal.append(decimal)
            cifrado_binario_lista.append(byte_cifrado)
            detalhes_xor.append({
                'letra': letra,
                'ascii': ord(letra) if letra else '',
                'binario': byte_texto,
                'chave_letra': chave_letra,
                'chave_binario': byte_chave,
                'xor_binario': byte_cifrado,
                'resultado_decimal': decimal
            })

        return {
            'texto_original': texto,
            'chave': chave,
            'texto_binario': texto_bin,
            'chave_binaria': chave_bin,
            'cifrado_binario': cifrado_binario_lista,
            'cifrado_decimal': cifrado_decimal,
            'cifrado_texto': self._binario_para_texto(cifrado_bin),
            'detalhes_xor': detalhes_xor
        }
    
    def descriptografar(self, cifrado_decimal, chave):
        """
        Descriptografa usando OTP
        
        Args:
            cifrado_decimal (list): Lista de valores decimais cifrados
            chave (str): Chave usada na criptografia
            
        Returns:
            dict: Dicionário com resultado e informações
        """
        # Converter decimal para binário
        cifrado_bin = ''.join(self._decimal_para_binario(d) for d in cifrado_decimal)
        
        # Converter chave para binário
        chave_bin = self._texto_para_binario(chave)
        
        # Aplicar XOR (descriptografia)
        texto_bin = self._xor_binario(cifrado_bin, chave_bin)
        
        # Converter binário para texto
        texto_original = self._binario_para_texto(texto_bin)
        
        return {
            'cifrado_decimal': cifrado_decimal,
            'chave': chave,
            'cifrado_binario': cifrado_bin,
            'chave_binaria': chave_bin,
            'texto_binario': texto_bin,
            'texto_original': texto_original
        }


# Exemplo de uso
if __name__ == "__main__":
    otp = OTPCipher()
    
    print("=" * 70)
    print("OTP - ONE TIME PAD (CIFRA DE USO ÚNICO)")
    print("=" * 70)
    
    # Exemplo 1
    print("\n📝 EXEMPLO 1: Criptografia com OTP")
    print("-" * 70)
    
    mensagem = "HELLO"
    print(f"Mensagem Original: {mensagem}")
    
    # Gerar chave aleatória
    chave = otp.gerar_chave(len(mensagem))
    print(f"Chave Gerada: {chave}")
    
    # Criptografar
    resultado_cripto = otp.criptografar(mensagem, chave)
    
    print(f"\n🔢 Conversões:")
    print(f"Mensagem (binário): {resultado_cripto['texto_binario']}")
    print(f"Chave (binário):    {resultado_cripto['chave_binaria']}")
    print(f"XOR (binário):      {resultado_cripto['cifrado_binario']}")
    
    print(f"\n🔒 Resultado Criptografado:")
    print(f"Decimal (base 10): {resultado_cripto['cifrado_decimal']}")
    print(f"Binário: {resultado_cripto['cifrado_binario']}")
    
    # Descriptografar
    print("\n🔓 Descriptografando...")
    resultado_descripto = otp.descriptografar(
        resultado_cripto['cifrado_decimal'],
        chave
    )
    
    print(f"Mensagem Recuperada: {resultado_descripto['texto_original']}")
    
    # Exemplo 2 - Com chave específica
    print("\n" + "=" * 70)
    print("📝 EXEMPLO 2: Com chave específica")
    print("-" * 70)
    
    mensagem2 = "OTP"
    chave2 = "KEY"
    
    print(f"Mensagem: {mensagem2}")
    print(f"Chave: {chave2}")
    
    resultado2 = otp.criptografar(mensagem2, chave2)
    
    print(f"\n🔢 Tabela de Conversão:")
    print(f"{'Caractere':<12} {'ASCII':<8} {'Binário':<10} {'Operação':<12} {'Resultado'}")
    print("-" * 70)
    
    for i, char in enumerate(mensagem2):
        char_key = chave2[i]
        ascii_msg = ord(char)
        ascii_key = ord(char_key)
        bin_msg = format(ascii_msg, '08b')
        bin_key = format(ascii_key, '08b')
        
        print(f"{char:<12} {ascii_msg:<8} {bin_msg:<10}")
        print(f"{char_key} (chave)  {ascii_key:<8} {bin_key:<10} XOR")
        print(f"{'─'*12} {'─'*8} {'─'*10} {'─'*12} {resultado2['cifrado_decimal'][i]}")
        print()
    
    print(f"🔒 Cifrado (decimal): {resultado2['cifrado_decimal']}")
    
    # Exemplo 3 - Demonstração de segurança
    print("\n" + "=" * 70)
    print("🔐 POR QUE OTP É SEGURA?")
    print("=" * 70)
    
    print("\n✅ Vantagens:")
    print("1. Teoricamente inquebrável (se usada corretamente)")
    print("2. Cada bit tem 50% de chance de ser 0 ou 1")
    print("3. Sem a chave, o cifrado parece completamente aleatório")
    
    print("\n⚠️ Requisitos para segurança:")
    print("1. A chave deve ser verdadeiramente aleatória")
    print("2. A chave deve ter o mesmo tamanho da mensagem")
    print("3. A chave deve ser usada apenas UMA VEZ (daí o nome)")
    print("4. A chave deve ser mantida em segredo")
    
    print("\n💡 Aplicações:")
    print("- Comunicações diplomáticas de alto nível")
    print("- Linha direta Moscou-Washington (Guerra Fria)")
    print("- Sistemas militares críticos")
    
    print("\n" + "=" * 70)
