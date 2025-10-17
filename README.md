# 🔐 Sistema Web de Criptografia

## 📋 Descrição do Projeto

Este projeto apresenta um **sistema web completo** com implementações educacionais de três métodos de criptografia:

1. **Cifra de César** - Cifra de substituição monoalfabética
2. **Cifra de Vigenère** - Cifra de substituição polialfabética  
3. **Cifra RSA** - Criptografia de chave pública

## 🌐 Sistema Web Interativo

### ✨ Acesse em: **http://localhost:5000**

O projeto inclui:
- 🖥️ **Interface Web Moderna** com Bootstrap 5
- 🎨 **Design Responsivo** (funciona em qualquer dispositivo)
- ⚡ **APIs REST** para processamento
- 📊 **Comparação visual** entre as cifras
- 🎓 **Conteúdo educacional** integrado

## 🎯 Objetivos

- Compreender os fundamentos da criptografia
- Implementar algoritmos de cifragem clássicos e modernos
- Comparar diferentes níveis de segurança através de interface visual
- Demonstrar a evolução dos métodos criptográficos
- Criar um sistema web completo e funcional

## 📁 Estrutura do Projeto

```
projeto-criptografia/
│
├── app.py                      # 🌐 Aplicação Flask (Sistema Web)
├── caesar_cipher.py            # Implementação da Cifra de César
├── vigenere_cipher.py          # Implementação da Cifra de Vigenère
├── rsa_cipher.py               # Implementação da Cifra RSA
├── main.py                     # Programa de console com menu interativo
│
├── templates/                  # 📄 Templates HTML
│   ├── index.html             # Página inicial
│   ├── cesar.html             # Interface César
│   ├── vigenere.html          # Interface Vigenère
│   ├── rsa.html               # Interface RSA
│   └── comparacao.html        # Comparação de cifras
│
├── static/                     # 🎨 Arquivos estáticos
│   ├── css/
│   │   └── style.css          # Estilos personalizados
│   └── js/
│       ├── cesar.js           # Lógica JavaScript César
│       ├── vigenere.js        # Lógica JavaScript Vigenère
│       ├── rsa.js             # Lógica JavaScript RSA
│       └── comparacao.js      # Lógica JavaScript Comparação
│
├── README.md                   # Este arquivo
├── GUIA_SISTEMA_WEB.md        # Guia completo do sistema web
├── APRESENTACAO.md            # Guia para apresentação
├── RESUMO.py                  # Resumo executivo
└── requirements.txt           # Dependências Python
```

## 🚀 Como Executar

### Requisitos
- Python 3.6 ou superior
- Flask 3.0 (será instalado automaticamente)

### 1️⃣ Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2️⃣ Executar o Sistema Web
```bash
python app.py
```

Depois acesse: **http://localhost:5000**

### 3️⃣ Alternativa: Programa de Console
```bash
python main.py
```

### Executar Cifras Individualmente
```bash
# Cifra de César
python caesar_cipher.py

# Cifra de Vigenère
python vigenere_cipher.py

# Cifra RSA
python rsa_cipher.py
```

## 📚 Descrição das Cifras

### 1. Cifra de César

**Conceito:** Cada letra do texto é deslocada um número fixo de posições no alfabeto.

**Exemplo:**
- Texto: `HELLO`
- Chave: `3`
- Cifrado: `KHOOR`

**Características:**
- ✅ Simples de implementar
- ❌ Facilmente quebrável (apenas 26 possibilidades)
- 📚 Uso histórico: Júlio César

**Funções Disponíveis:**
- `criptografar(texto, chave)` - Criptografa o texto
- `descriptografar(texto_cifrado, chave)` - Descriptografa o texto
- `ataque_forca_bruta(texto_cifrado)` - Tenta todas as chaves possíveis

### 2. Cifra de Vigenère

**Conceito:** Usa uma palavra-chave para aplicar múltiplas cifras de César, tornando a análise de frequência mais difícil.

**Exemplo:**
- Texto: `HELLO`
- Chave: `KEY`
- Cifrado: `RIJVS`

**Características:**
- ✅ Mais segura que César
- ✅ Resistente à análise de frequência simples
- ❌ Vulnerável ao teste de Kasiski
- 📚 Conhecida como "a cifra indecifrável" por séculos

**Funções Disponíveis:**
- `criptografar(texto, chave)` - Criptografa com palavra-chave
- `descriptografar(texto_cifrado, chave)` - Descriptografa
- `gerar_tabela_vigenere()` - Gera a Tabula Recta

### 3. Cifra RSA

**Conceito:** Sistema de criptografia assimétrica que usa um par de chaves (pública e privada) baseado na dificuldade de fatorar números grandes.

**Exemplo:**
```
Chave Pública: (e, n) = (123, 45667)
Chave Privada: (d, n) = (987, 45667)
Texto: "OLA" → [12345, 67890, 11223]
```

**Características:**
- ✅ Altamente segura
- ✅ Permite comunicação sem compartilhar segredos
- ✅ Base da segurança na internet (HTTPS, SSL/TLS)
- 📚 Desenvolvida em 1977 por Rivest, Shamir e Adleman

**Funções Disponíveis:**
- `gerar_chaves()` - Gera par de chaves pública/privada
- `criptografar(mensagem, chave_publica)` - Criptografa
- `descriptografar(mensagem_cifrada, chave_privada)` - Descriptografa
- `exibir_chaves()` - Mostra as chaves geradas

## 🎮 Funcionalidades do Menu Principal

O programa `main.py` oferece:

1. **Demonstração Individual** - Execute cada cifra separadamente
2. **Modo Interativo** - Digite suas próprias mensagens
3. **Comparação de Cifras** - Veja as diferenças lado a lado
4. **Demonstração Completa** - Execute todas as cifras em sequência
5. **Interface Amigável** - Menu colorido e organizado

## 💡 Exemplos de Uso

### Exemplo 1: Cifra de César no Python
```python
from caesar_cipher import CaesarCipher

cifra = CaesarCipher()
texto = "MENSAGEM SECRETA"
chave = 5

# Criptografar
cifrado = cifra.criptografar(texto, chave)
print(cifrado)  # RJSXFLJR XJHWJYF

# Descriptografar
original = cifra.descriptografar(cifrado, chave)
print(original)  # MENSAGEM SECRETA
```

### Exemplo 2: Cifra de Vigenère no Python
```python
from vigenere_cipher import VigenereCipher

cifra = VigenereCipher()
texto = "ATAQUE AO AMANHECER"
chave = "SEGREDO"

# Criptografar
cifrado = cifra.criptografar(texto, chave)
print(cifrado)  # STCQWI CS SMSUHIMIV

# Descriptografar
original = cifra.descriptografar(cifrado, chave)
print(original)  # ATAQUE AO AMANHECER
```

### Exemplo 3: Cifra RSA no Python
```python
from rsa_cipher import RSACipher

rsa = RSACipher()

# Gerar chaves
chave_pub, chave_priv = rsa.gerar_chaves()

# Criptografar
mensagem = "SECRETO"
cifrado = rsa.criptografar(mensagem)
print(cifrado)  # [12345, 67890, ...]

# Descriptografar
original = rsa.descriptografar(cifrado)
print(original)  # SECRETO
```

## 🔍 Conceitos Importantes

### Criptografia Simétrica vs Assimétrica

**Simétrica (César, Vigenère):**
- Usa a mesma chave para criptografar e descriptografar
- Requer compartilhamento seguro da chave
- Mais rápida

**Assimétrica (RSA):**
- Usa par de chaves (pública/privada)
- Não requer compartilhamento de segredos
- Mais lenta, mas mais segura para troca de chaves

### Níveis de Segurança

| Cifra | Segurança | Motivo |
|-------|-----------|---------|
| César | ⭐ Muito Baixa | Apenas 26 possibilidades |
| Vigenère | ⭐⭐⭐ Média | Vulnerável a ataques estatísticos |
| RSA | ⭐⭐⭐⭐⭐ Alta | Baseada em problema matemático difícil |

## 📊 Comparação de Desempenho

- **César**: Instantâneo (O(n))
- **Vigenère**: Rápido (O(n))
- **RSA**: Mais lento devido a operações com números grandes (O(log n)³)

## 🎓 Aplicações Práticas

### Cifra de César
- Educação e ensino de criptografia básica
- Puzzles e jogos
- ROT13 (variação com chave 13)

### Cifra de Vigenère
- Contextos históricos
- Entender criptografia polialfabética
- Base para cifras mais complexas

### Cifra RSA
- ✅ HTTPS/SSL/TLS (segurança web)
- ✅ Assinaturas digitais
- ✅ Criptografia de email (PGP)
- ✅ Certificados digitais
- ✅ Autenticação

## 🛡️ Limitações de Segurança

⚠️ **AVISO**: Esta implementação é para fins **educacionais** apenas!

- A implementação RSA usa números pequenos (não segura para uso real)
- Não há proteção contra ataques de timing
- Não usa padding adequado (OAEP)
- Para uso em produção, use bibliotecas como `cryptography` ou `PyCrypto`

## 📖 Referências e Aprendizado

### Livros Recomendados
- "Criptografia e Segurança de Redes" - William Stallings
- "Applied Cryptography" - Bruce Schneier

### Links Úteis
- [Wikipedia - Criptografia](https://pt.wikipedia.org/wiki/Criptografia)
- [Khan Academy - Cryptography](https://www.khanacademy.org/computing/computer-science/cryptography)

## 👨‍💻 Desenvolvimento

Este projeto foi desenvolvido como parte de um curso de Introdução à Criptografia, demonstrando:

- Implementação de algoritmos clássicos
- Programação orientada a objetos em Python
- Interface de usuário via console
- Documentação técnica

## 📝 Licença

Este projeto é de código aberto para fins educacionais.

## 🤝 Contribuições

Sugestões e melhorias são bem-vindas!

---

**Desenvolvido para fins acadêmicos e educacionais** 🎓

**Data:** Outubro de 2025
