# 🌐 GUIA DO SISTEMA WEB DE CRIPTOGRAFIA

## 🎉 PARABÉNS! SEU SISTEMA WEB ESTÁ FUNCIONANDO!

O sistema está rodando em: **http://localhost:5000**

---

## 📱 ESTRUTURA DO SISTEMA WEB

### ✅ Páginas Criadas:

1. **Página Inicial** (`/`) - http://localhost:5000
   - Apresentação do projeto
   - Cards para cada cifra
   - Links de navegação

2. **Cifra de César** (`/cesar`) - http://localhost:5000/cesar
   - Criptografar texto
   - Descriptografar texto
   - Ataque de força bruta

3. **Cifra de Vigenère** (`/vigenere`) - http://localhost:5000/vigenere
   - Criptografar com palavra-chave
   - Descriptografar
   - Explicações sobre polialfabética

4. **Cifra RSA** (`/rsa`) - http://localhost:5000/rsa
   - Gerar chaves pública/privada
   - Criptografar mensagem
   - Descriptografar mensagem
   - Conceitos de chave assimétrica

5. **Comparação** (`/comparacao`) - http://localhost:5000/comparacao
   - Comparar todas as cifras lado a lado
   - Tabela comparativa
   - Timeline histórica
   - Aplicações práticas

---

## 🚀 COMO USAR O SISTEMA

### Iniciando o Servidor:

```bash
cd "c:\Users\Pichau\Documents\projeto-criptografia"
python app.py
```

### Parando o Servidor:

Pressione **Ctrl+C** no terminal

### Acessando:

Abra seu navegador em: **http://localhost:5000**

---

## 🎯 DEMONSTRAÇÃO PARA APRESENTAÇÃO

### Roteiro Sugerido (10-15 minutos):

#### 1. **PÁGINA INICIAL (2 min)**
   - Mostre a página principal
   - Destaque os 3 cards das cifras
   - Explique brevemente cada uma

#### 2. **CIFRA DE CÉSAR (3 min)**
   - Acesse: http://localhost:5000/cesar
   - **Demonstração:**
     - Digite: "HELLO WORLD"
     - Chave: 3
     - Clique em "Criptografar"
     - Resultado: "KHOOR ZRUOG"
   - **Ataque de Força Bruta:**
     - Clique em "Executar Ataque"
     - Mostre que é fácil quebrar (26 possibilidades)

#### 3. **CIFRA DE VIGENÈRE (3 min)**
   - Acesse: http://localhost:5000/vigenere
   - **Demonstração:**
     - Digite: "ATTACK AT DAWN"
     - Palavra-chave: "SECRET"
     - Clique em "Criptografar"
     - Resultado: "SXVRGD SX FRAG"
   - **Explicar:** Por que é mais segura (múltiplas substituições)

#### 4. **CIFRA RSA (4 min)**
   - Acesse: http://localhost:5000/rsa
   - **Demonstração:**
     1. Clique em "Gerar Novas Chaves"
        - Mostre chave pública e privada
     2. Digite: "OLA"
     3. Clique em "Criptografar com Chave Pública"
        - Mostre os números gerados
     4. Clique em "Descriptografar com Chave Privada"
        - Mostre que recupera a mensagem original
   - **Explicar:** Conceito de chave pública vs privada

#### 5. **COMPARAÇÃO (3 min)**
   - Acesse: http://localhost:5000/comparacao
   - Digite um texto (ex: "HELLO")
   - Clique em "Comparar Todas as Cifras"
   - **Mostre:**
     - Os 3 resultados lado a lado
     - Tabela comparativa
     - Timeline histórica
     - Aplicações práticas de cada uma

---

## 💻 ARQUITETURA DO SISTEMA

### Backend (Python/Flask):
```
app.py
├── Rotas HTML (/)
│   ├── / → index.html
│   ├── /cesar → cesar.html
│   ├── /vigenere → vigenere.html
│   ├── /rsa → rsa.html
│   └── /comparacao → comparacao.html
│
└── APIs REST (/api/...)
    ├── /api/cesar/criptografar
    ├── /api/cesar/descriptografar
    ├── /api/cesar/forca-bruta
    ├── /api/vigenere/criptografar
    ├── /api/vigenere/descriptografar
    ├── /api/rsa/gerar-chaves
    ├── /api/rsa/criptografar
    ├── /api/rsa/descriptografar
    └── /api/comparar
```

### Frontend:
```
templates/
├── index.html          (Página inicial)
├── cesar.html          (Interface César)
├── vigenere.html       (Interface Vigenère)
├── rsa.html            (Interface RSA)
└── comparacao.html     (Interface Comparação)

static/
├── css/
│   └── style.css       (Estilos personalizados)
└── js/
    ├── cesar.js        (Lógica César)
    ├── vigenere.js     (Lógica Vigenère)
    ├── rsa.js          (Lógica RSA)
    └── comparacao.js   (Lógica Comparação)
```

---

## 🎨 RECURSOS VISUAIS

### ✅ Implementado:

- **Design Responsivo** - Funciona em desktop, tablet e celular
- **Bootstrap 5** - Framework CSS moderno
- **Font Awesome** - Ícones bonitos
- **Gradientes** - Cores vibrantes (roxo/azul)
- **Animações** - Fade-in, hover effects
- **Cards** - Interface organizada
- **Loading Spinners** - Feedback visual
- **Alerts** - Mensagens de sucesso/erro
- **Timeline** - História da criptografia
- **Badges** - Níveis de segurança

---

## 📊 FUNCIONALIDADES IMPLEMENTADAS

### Cifra de César:
- ✅ Criptografar com chave numérica (0-25)
- ✅ Descriptografar
- ✅ Ataque de força bruta (testa todas as 26 chaves)
- ✅ Interface interativa
- ✅ Validações de entrada

### Cifra de Vigenère:
- ✅ Criptografar com palavra-chave
- ✅ Descriptografar
- ✅ Validação de chave (apenas letras)
- ✅ Explicações sobre polialfabética
- ✅ Comparação com César

### Cifra RSA:
- ✅ Gerar par de chaves (pública/privada)
- ✅ Criptografar com chave pública
- ✅ Descriptografar com chave privada
- ✅ Exibição das chaves geradas
- ✅ Conversão caractere → número
- ✅ Conceitos de segurança

### Comparação:
- ✅ Processar mesmo texto com as 3 cifras
- ✅ Exibição lado a lado
- ✅ Tabela comparativa completa
- ✅ Timeline histórica
- ✅ Aplicações práticas
- ✅ Análise de segurança

---

## 🔧 TECNOLOGIAS UTILIZADAS

### Backend:
- **Python 3.11** - Linguagem
- **Flask 3.0** - Framework web
- **Classes personalizadas** - CaesarCipher, VigenereCipher, RSACipher

### Frontend:
- **HTML5** - Estrutura
- **CSS3** - Estilos (+ gradientes, animações)
- **JavaScript ES6+** - Interatividade (async/await, fetch API)
- **Bootstrap 5.3** - Framework CSS
- **Font Awesome 6.4** - Ícones

### APIs:
- **REST API** - Endpoints JSON
- **AJAX** - Requisições assíncronas
- **JSON** - Formato de dados

---

## 📝 TESTANDO O SISTEMA

### Teste 1: Cifra de César
```
URL: http://localhost:5000/cesar
Texto: HELLO WORLD
Chave: 3
Esperado: KHOOR ZRUOG
```

### Teste 2: Vigenère
```
URL: http://localhost:5000/vigenere
Texto: ATTACK AT DAWN
Chave: SECRET
Esperado: SXVRGD SX FRAG
```

### Teste 3: RSA
```
URL: http://localhost:5000/rsa
1. Gerar chaves → OK
2. Texto: OLA
3. Criptografar → [números]
4. Descriptografar → OLA
```

### Teste 4: Comparação
```
URL: http://localhost:5000/comparacao
Texto: HELLO
Resultado: 3 cifras diferentes lado a lado
```

---

## 🌟 DIFERENCIAIS DO SISTEMA WEB

1. ✅ **Interface Moderna** - Design profissional com Bootstrap
2. ✅ **Responsivo** - Funciona em qualquer dispositivo
3. ✅ **Interativo** - Resultados em tempo real
4. ✅ **Educacional** - Explicações em cada página
5. ✅ **Comparativo** - Veja as diferenças lado a lado
6. ✅ **Completo** - 3 cifras diferentes
7. ✅ **Validações** - Trata erros de entrada
8. ✅ **Visual** - Ícones, cores, animações
9. ✅ **APIs REST** - Backend organizado
10. ✅ **Documentado** - Código comentado

---

## 🎤 PONTOS-CHAVE PARA APRESENTAÇÃO

### Ao mostrar o sistema, enfatize:

1. **"É um sistema WEB completo"** - Não é apenas console
2. **"Interface moderna e profissional"** - Bootstrap, design bonito
3. **"3 cifras diferentes"** - César, Vigenère, RSA
4. **"Educacional"** - Explicações, comparações
5. **"Interativo"** - Digite e veja o resultado instantaneamente
6. **"Seguro"** - APIs REST, validações
7. **"Completo"** - Frontend + Backend integrados

---

## 🚨 SOLUÇÃO DE PROBLEMAS

### Erro: "Não consegue conectar"
```bash
# Verifique se o servidor está rodando
# Deve ver: "Running on http://127.0.0.1:5000"
```

### Erro: "ModuleNotFoundError: No module named 'flask'"
```bash
pip install Flask
```

### Erro: "Porta 5000 já está em uso"
```python
# No app.py, mude a porta:
app.run(debug=True, host='0.0.0.0', port=5001)
```

---

## 📱 ACESSANDO DE OUTROS DISPOSITIVOS

O servidor está acessível na rede local:

```
http://192.168.0.187:5000
```

Qualquer dispositivo na mesma rede Wi-Fi pode acessar!

---

## 🎯 CHECKLIST FINAL

- [x] Sistema web funcionando
- [x] 5 páginas HTML criadas
- [x] Design responsivo com Bootstrap
- [x] APIs REST implementadas
- [x] 3 cifras funcionando corretamente
- [x] Comparação lado a lado
- [x] Validações de entrada
- [x] Mensagens de erro/sucesso
- [x] Loading spinners
- [x] Documentação completa

---

## 🎉 PRONTO PARA APRESENTAR!

Seu sistema web de criptografia está **100% funcional** e pronto para ser apresentado!

### Comandos Rápidos:

```bash
# Iniciar servidor
cd "c:\Users\Pichau\Documents\projeto-criptografia"
python app.py

# Acessar
http://localhost:5000
```

**Boa sorte na apresentação! 🚀🔐**

---

**Data:** Outubro 2025  
**Projeto:** Sistema Web de Criptografia  
**Status:** ✅ COMPLETO E FUNCIONANDO
