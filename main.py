"""
PROJETO DE INTRODUÇÃO À CRIPTOGRAFIA
Programa Principal - Demonstração Integrada de Todas as Cifras

Este programa demonstra três métodos clássicos de criptografia:
1. Cifra de César
2. Cifra de Vigenère
3. Cifra RSA
"""

from caesar_cipher import CaesarCipher
from vigenere_cipher import VigenereCipher
from rsa_cipher import RSACipher
import os


def limpar_tela():
    """Limpa a tela do console"""
    os.system('cls' if os.name == 'nt' else 'clear')


def exibir_cabecalho():
    """Exibe o cabeçalho do programa"""
    print("=" * 70)
    print(" " * 15 + "PROJETO DE CRIPTOGRAFIA")
    print(" " * 10 + "Demonstração de Cifras Clássicas e Modernas")
    print("=" * 70)


def menu_principal():
    """Exibe o menu principal"""
    print("\n╔════════════════════════════════════════════════════════════════════╗")
    print("║                        MENU PRINCIPAL                              ║")
    print("╠════════════════════════════════════════════════════════════════════╣")
    print("║  1 - Cifra de César                                                ║")
    print("║  2 - Cifra de Vigenère                                             ║")
    print("║  3 - Cifra RSA                                                     ║")
    print("║  4 - Comparação entre Cifras                                       ║")
    print("║  5 - Demonstração Completa                                         ║")
    print("║  0 - Sair                                                          ║")
    print("╚════════════════════════════════════════════════════════════════════╝")


def demonstrar_cesar():
    """Demonstra a Cifra de César"""
    print("\n" + "=" * 70)
    print(" " * 25 + "CIFRA DE CÉSAR")
    print("=" * 70)
    
    print("\nA Cifra de César é uma das técnicas de criptografia mais antigas.")
    print("Cada letra é substituída por outra letra que está um número fixo")
    print("de posições adiante no alfabeto.\n")
    
    cifra = CaesarCipher()
    
    # Exemplo interativo
    texto = input("Digite o texto para criptografar (ou ENTER para exemplo): ").strip()
    if not texto:
        texto = "CRIPTOGRAFIA"
    
    try:
        chave = input("Digite a chave (número de deslocamento, ou ENTER para 3): ").strip()
        chave = int(chave) if chave else 3
    except:
        chave = 3
    
    print(f"\n📝 Texto Original: {texto}")
    print(f"🔑 Chave: {chave}")
    
    cifrado = cifra.criptografar(texto, chave)
    print(f"🔒 Texto Criptografado: {cifrado}")
    
    decifrado = cifra.descriptografar(cifrado, chave)
    print(f"🔓 Texto Descriptografado: {decifrado}")
    
    # Mostrar ataque de força bruta
    print("\n" + "-" * 70)
    print("Demonstração de Ataque de Força Bruta:")
    print(f"Tentando quebrar: '{cifrado}'\n")
    
    resultados = cifra.ataque_forca_bruta(cifrado)
    for i, resultado in enumerate(resultados[:5]):
        print(resultado)
    print(f"... e mais {len(resultados) - 5} possibilidades")
    
    input("\n\nPressione ENTER para voltar ao menu...")


def demonstrar_vigenere():
    """Demonstra a Cifra de Vigenère"""
    print("\n" + "=" * 70)
    print(" " * 23 + "CIFRA DE VIGENÈRE")
    print("=" * 70)
    
    print("\nA Cifra de Vigenère é uma evolução da Cifra de César.")
    print("Usa uma palavra-chave para criar múltiplas substituições,")
    print("tornando-a mais segura.\n")
    
    cifra = VigenereCipher()
    
    # Exemplo interativo
    texto = input("Digite o texto para criptografar (ou ENTER para exemplo): ").strip()
    if not texto:
        texto = "SEGURANCA DA INFORMACAO"
    
    chave = input("Digite a palavra-chave (ou ENTER para 'CHAVE'): ").strip()
    if not chave:
        chave = "CHAVE"
    
    print(f"\n📝 Texto Original: {texto}")
    print(f"🔑 Palavra-chave: {chave}")
    
    cifrado = cifra.criptografar(texto, chave)
    print(f"🔒 Texto Criptografado: {cifrado}")
    
    decifrado = cifra.descriptografar(cifrado, chave)
    print(f"🔓 Texto Descriptografado: {decifrado}")
    
    # Comparação com César
    print("\n" + "-" * 70)
    print("Por que Vigenère é mais segura que César?")
    print("-" * 70)
    
    cesar = CaesarCipher()
    cesar_cifrado = cesar.criptografar(texto, 3)
    
    print(f"Mesmo texto com César (chave=3): {cesar_cifrado}")
    print(f"Com Vigenère (chave='{chave}'): {cifrado}")
    print("\nObserve que no César, a mesma letra sempre vira a mesma letra cifrada.")
    print("No Vigenère, a mesma letra pode ter diferentes cifras!")
    
    input("\n\nPressione ENTER para voltar ao menu...")


def demonstrar_rsa():
    """Demonstra a Cifra RSA"""
    print("\n" + "=" * 70)
    print(" " * 27 + "CIFRA RSA")
    print("=" * 70)
    
    print("\nRSA é um sistema de criptografia de chave pública.")
    print("Usa duas chaves: uma pública (para criptografar) e")
    print("uma privada (para descriptografar).\n")
    
    rsa = RSACipher()
    
    print("⏳ Gerando par de chaves RSA...")
    chave_pub, chave_priv = rsa.gerar_chaves()
    print("✅ Chaves geradas!\n")
    
    rsa.exibir_chaves()
    
    # Exemplo interativo
    texto = input("\nDigite uma mensagem curta (ou ENTER para 'SECRETO'): ").strip()
    if not texto:
        texto = "SECRETO"
    
    print(f"\n📝 Mensagem Original: {texto}")
    
    cifrado = rsa.criptografar(texto)
    print(f"🔒 Mensagem Criptografada (números): {cifrado}")
    
    decifrado = rsa.descriptografar(cifrado)
    print(f"🔓 Mensagem Descriptografada: {decifrado}")
    
    # Explicação da segurança
    print("\n" + "-" * 70)
    print("Conceito de Chave Pública vs Chave Privada:")
    print("-" * 70)
    print("🌐 Chave Pública: Pode ser compartilhada com todos")
    print("   → Qualquer pessoa pode CRIPTOGRAFAR mensagens para você")
    print("\n🔐 Chave Privada: Deve ser mantida em segredo")
    print("   → Apenas você pode DESCRIPTOGRAFAR as mensagens")
    print("\n💡 Isso permite comunicação segura sem compartilhar segredos!")
    
    input("\n\nPressione ENTER para voltar ao menu...")


def comparar_cifras():
    """Compara as três cifras lado a lado"""
    print("\n" + "=" * 70)
    print(" " * 22 + "COMPARAÇÃO DE CIFRAS")
    print("=" * 70)
    
    texto = "HELLO WORLD"
    
    print(f"\nTexto Original: '{texto}'\n")
    print("-" * 70)
    
    # César
    print("\n1️⃣  CIFRA DE CÉSAR (Chave = 3)")
    print("   Tipo: Cifra de Substituição Monoalfabética")
    cesar = CaesarCipher()
    cesar_cifrado = cesar.criptografar(texto, 3)
    print(f"   Resultado: {cesar_cifrado}")
    print("   Segurança: ⭐ (Baixa - facilmente quebrada)")
    
    # Vigenère
    print("\n2️⃣  CIFRA DE VIGENÈRE (Chave = 'KEY')")
    print("   Tipo: Cifra de Substituição Polialfabética")
    vigenere = VigenereCipher()
    vigenere_cifrado = vigenere.criptografar(texto, "KEY")
    print(f"   Resultado: {vigenere_cifrado}")
    print("   Segurança: ⭐⭐⭐ (Média - mais difícil de quebrar)")
    
    # RSA
    print("\n3️⃣  CIFRA RSA")
    print("   Tipo: Criptografia de Chave Pública")
    rsa = RSACipher()
    rsa.gerar_chaves()
    rsa_cifrado = rsa.criptografar(texto)
    print(f"   Resultado: {rsa_cifrado[:3]}... (números)")
    print("   Segurança: ⭐⭐⭐⭐⭐ (Alta - usada na internet)")
    
    # Resumo
    print("\n" + "=" * 70)
    print("RESUMO COMPARATIVO:")
    print("=" * 70)
    print("\n┌─────────────┬──────────────┬─────────────┬──────────────────┐")
    print("│ Cifra       │ Tipo de Chave│ Segurança   │ Uso Moderno      │")
    print("├─────────────┼──────────────┼─────────────┼──────────────────┤")
    print("│ César       │ Simétrica    │ Muito Baixa │ Apenas educação  │")
    print("│ Vigenère    │ Simétrica    │ Baixa       │ Raramente        │")
    print("│ RSA         │ Assimétrica  │ Alta        │ HTTPS, Email     │")
    print("└─────────────┴──────────────┴─────────────┴──────────────────┘")
    
    input("\n\nPressione ENTER para voltar ao menu...")


def demonstracao_completa():
    """Executa uma demonstração completa de todas as cifras"""
    print("\n" + "=" * 70)
    print(" " * 20 + "DEMONSTRAÇÃO COMPLETA")
    print("=" * 70)
    
    mensagem = "PROJETO DE CRIPTOGRAFIA"
    
    print(f"\nMensagem a ser criptografada: '{mensagem}'")
    print("\nProcessando com todas as cifras...\n")
    
    input("Pressione ENTER para continuar...")
    
    # César
    print("\n" + "▶" * 35)
    print("1. APLICANDO CIFRA DE CÉSAR")
    print("▶" * 35)
    cesar = CaesarCipher()
    cesar_cifrado = cesar.criptografar(mensagem, 5)
    print(f"Chave: 5")
    print(f"Resultado: {cesar_cifrado}")
    print(f"Descriptografado: {cesar.descriptografar(cesar_cifrado, 5)}")
    
    input("\nPressione ENTER para continuar...")
    
    # Vigenère
    print("\n" + "▶" * 35)
    print("2. APLICANDO CIFRA DE VIGENÈRE")
    print("▶" * 35)
    vigenere = VigenereCipher()
    vigenere_cifrado = vigenere.criptografar(mensagem, "SEGREDO")
    print(f"Palavra-chave: SEGREDO")
    print(f"Resultado: {vigenere_cifrado}")
    print(f"Descriptografado: {vigenere.descriptografar(vigenere_cifrado, 'SEGREDO')}")
    
    input("\nPressione ENTER para continuar...")
    
    # RSA
    print("\n" + "▶" * 35)
    print("3. APLICANDO CIFRA RSA")
    print("▶" * 35)
    rsa = RSACipher()
    print("Gerando chaves...")
    rsa.gerar_chaves()
    rsa.exibir_chaves()
    
    # Usar mensagem mais curta para RSA
    mensagem_rsa = "CRIPTO"
    print(f"\nMensagem: {mensagem_rsa}")
    rsa_cifrado = rsa.criptografar(mensagem_rsa)
    print(f"Resultado: {rsa_cifrado}")
    print(f"Descriptografado: {rsa.descriptografar(rsa_cifrado)}")
    
    print("\n" + "=" * 70)
    print("✅ DEMONSTRAÇÃO COMPLETA FINALIZADA!")
    print("=" * 70)
    
    input("\n\nPressione ENTER para voltar ao menu...")


def main():
    """Função principal do programa"""
    while True:
        limpar_tela()
        exibir_cabecalho()
        menu_principal()
        
        try:
            opcao = input("\nEscolha uma opção: ").strip()
            
            if opcao == "1":
                demonstrar_cesar()
            elif opcao == "2":
                demonstrar_vigenere()
            elif opcao == "3":
                demonstrar_rsa()
            elif opcao == "4":
                comparar_cifras()
            elif opcao == "5":
                demonstracao_completa()
            elif opcao == "0":
                print("\n👋 Obrigado por usar o programa!")
                print("=" * 70)
                break
            else:
                print("\n❌ Opção inválida! Tente novamente.")
                input("Pressione ENTER para continuar...")
        
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrompido pelo usuário.")
            break
        except Exception as e:
            print(f"\n❌ Erro: {e}")
            input("Pressione ENTER para continuar...")


if __name__ == "__main__":
    print("\n")
    print("*" * 70)
    print("*" + " " * 68 + "*")
    print("*" + " " * 18 + "BEM-VINDO AO PROJETO DE" + " " * 27 + "*")
    print("*" + " " * 22 + "CRIPTOGRAFIA" + " " * 34 + "*")
    print("*" + " " * 68 + "*")
    print("*" * 70)
    print("\n")
    input("Pressione ENTER para iniciar...")
    
    main()
