"""
Sistema Web de Criptografia
Aplicação Flask para demonstração de cifras
"""

from flask import Flask, render_template, request, jsonify
from caesar_cipher import CaesarCipher
from vigenere_cipher import VigenereCipher
from rsa_cipher import RSACipher
from otp_cipher import OTPCipher
from hill_cipher import HillCipher

app = Flask(__name__)

# Instanciar as cifras
cesar = CaesarCipher()
vigenere = VigenereCipher()
otp = OTPCipher()
hill = HillCipher()
## Removido: rsa_instance = None

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')

@app.route('/cesar')
def cesar_page():
    """Página da Cifra de César"""
    return render_template('cesar.html')

@app.route('/vigenere')
def vigenere_page():
    """Página da Cifra de Vigenère"""
    return render_template('vigenere.html')

## Removido: rota da página RSA

@app.route('/otp')
def otp_page():
    """Página da Cifra OTP"""
    return render_template('otp.html')

@app.route('/hill')
def hill_page():
    """Página da Cifra de Hill"""
    return render_template('hill.html')

@app.route('/comparacao')
def comparacao_page():
    """Página de comparação entre cifras"""
    return render_template('comparacao.html')

# ==================== APIs ====================

@app.route('/api/cesar/criptografar', methods=['POST'])
def cesar_criptografar():
    """API para criptografar com César"""
    try:
        data = request.get_json()
        texto = data.get('texto', '')
        chave = int(data.get('chave', 3))
        
        resultado = cesar.criptografar(texto, chave)
        
        return jsonify({
            'sucesso': True,
            'resultado': resultado,
            'texto_original': texto,
            'chave': chave
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

@app.route('/api/cesar/descriptografar', methods=['POST'])
def cesar_descriptografar():
    """API para descriptografar com César"""
    try:
        data = request.get_json()
        texto = data.get('texto', '')
        chave = int(data.get('chave', 3))
        
        resultado = cesar.descriptografar(texto, chave)
        
        return jsonify({
            'sucesso': True,
            'resultado': resultado,
            'texto_cifrado': texto,
            'chave': chave
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

@app.route('/api/cesar/forca-bruta', methods=['POST'])
def cesar_forca_bruta():
    """API para ataque de força bruta no César"""
    try:
        data = request.get_json()
        texto = data.get('texto', '')
        
        resultados = cesar.ataque_forca_bruta(texto)
        
        return jsonify({
            'sucesso': True,
            'resultados': resultados
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

@app.route('/api/vigenere/criptografar', methods=['POST'])
def vigenere_criptografar():
    """API para criptografar com Vigenère"""
    try:
        data = request.get_json()
        texto = data.get('texto', '')
        chave = data.get('chave', 'CHAVE')
        
        resultado = vigenere.criptografar(texto, chave)
        
        return jsonify({
            'sucesso': True,
            'resultado': resultado,
            'texto_original': texto,
            'chave': chave
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

@app.route('/api/vigenere/descriptografar', methods=['POST'])
def vigenere_descriptografar():
    """API para descriptografar com Vigenère"""
    try:
        data = request.get_json()
        texto = data.get('texto', '')
        chave = data.get('chave', 'CHAVE')
        
        resultado = vigenere.descriptografar(texto, chave)
        
        return jsonify({
            'sucesso': True,
            'resultado': resultado,
            'texto_cifrado': texto,
            'chave': chave
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

## Removido: APIs da cifra RSA

@app.route('/api/otp/gerar-chave', methods=['POST'])
def otp_gerar_chave():
    """API para gerar chave OTP"""
    try:
        data = request.get_json()
        tamanho = int(data.get('tamanho', 10))
        
        chave = otp.gerar_chave(tamanho)
        
        return jsonify({
            'sucesso': True,
            'chave': chave,
            'tamanho': len(chave)
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

@app.route('/api/otp/criptografar', methods=['POST'])
def otp_criptografar():
    """API para criptografar com OTP"""
    try:
        data = request.get_json()
        texto = data.get('texto', '')
        chave = data.get('chave', '')
        
        resultado = otp.criptografar(texto, chave)
        
        return jsonify({
            'sucesso': True,
            'resultado': resultado
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

@app.route('/api/otp/descriptografar', methods=['POST'])
def otp_descriptografar():
    """API para descriptografar com OTP"""
    try:
        data = request.get_json()
        cifrado_decimal = data.get('cifrado_decimal', [])
        chave = data.get('chave', '')
        
        resultado = otp.descriptografar(cifrado_decimal, chave)
        
        return jsonify({
            'sucesso': True,
            'resultado': resultado
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

@app.route('/api/hill/criptografar', methods=['POST'])
def hill_criptografar():
    """API para criptografar com Hill"""
    try:
        data = request.get_json()
        texto = data.get('texto', '')
        chave = data.get('chave', '')
        
        # Registrar posições de espaços e tamanho original para permitir reconstrução
        espacos = [i for i, ch in enumerate(texto) if ch == ' ']
        original_length = len(texto)

        resultado = hill.criptografar(texto, chave)

        # Anexar metadados para permitir reconstrução de espaços na descriptografia
        resultado['espacos'] = espacos
        resultado['original_length'] = original_length

        return jsonify({
            'sucesso': True,
            'resultado': resultado
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400


@app.route('/api/hill/validar-chave', methods=['POST'])
def hill_validar_chave():
    """Valida se a chave da Cifra de Hill gera uma matriz invertível modulo 26"""
    try:
        data = request.get_json()
        chave = data.get('chave', '')

        if not chave:
            return jsonify({
                'sucesso': False,
                'invertivel': False,
                'erro': 'Chave vazia'
            }), 400

        tamanho = 2 if len(chave) <= 4 else 3
        matriz = hill._chave_para_matriz(chave, tamanho)

        det = hill._determinante_mod(matriz)
        det_inv = hill._inverso_modular(det, hill.n)

        if det == 0:
            return jsonify({
                'sucesso': True,
                'invertivel': False,
                'erro': 'Determinante 0 (não invertível)'
            })

        if det_inv is None:
            return jsonify({
                'sucesso': True,
                'invertivel': False,
                'erro': f'Determinante {det} não tem inverso modular em mod {hill.n}'
            })

        return jsonify({
            'sucesso': True,
            'invertivel': True,
            'determinante': det
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

@app.route('/api/hill/descriptografar', methods=['POST'])
def hill_descriptografar():
    """API para descriptografar com Hill"""
    try:
        data = request.get_json()
        texto_cifrado = data.get('texto_cifrado', '')
        chave = data.get('chave', '')
        
        resultado = hill.descriptografar(texto_cifrado, chave)

        # Se o cliente fornecer metadados de espaços, reconstruir o texto com espaços
        espacos = data.get('espacos')
        original_length = data.get('original_length')

        if isinstance(resultado, dict) and resultado.get('sucesso') is True and espacos and original_length:
            # texto_original é a string sem espaços; reconstruir inserindo espaços nas posições originais
            letras = list(resultado.get('texto_original', ''))
            reconstruido = []
            li = 0
            for i in range(original_length):
                if i in espacos:
                    reconstruido.append(' ')
                else:
                    if li < len(letras):
                        reconstruido.append(letras[li])
                        li += 1
                    else:
                        # Se faltar letra devido a padding, inserir vazio
                        reconstruido.append('')

            resultado['texto_original_com_espacos'] = ''.join(reconstruido)

        # O método `descriptografar` pode retornar um dict com 'sucesso': False e 'erro'.
        if isinstance(resultado, dict) and resultado.get('sucesso') is False:
            return jsonify({
                'sucesso': False,
                'erro': resultado.get('erro', 'Erro desconhecido ao descriptografar')
            }), 400

        return jsonify({
            'sucesso': True,
            'resultado': resultado
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

@app.route('/api/comparar', methods=['POST'])
def comparar_cifras():
    """API para comparar todas as 5 cifras"""
    try:
        data = request.get_json()
        texto = data.get('texto', 'HELLO')
        
        # César
        cesar_resultado = cesar.criptografar(texto, 3)
        
        # Vigenère
        vigenere_resultado = vigenere.criptografar(texto, 'KEY')
        
        # OTP
        chave_otp = otp.gerar_chave(len(texto))
        otp_resultado = otp.criptografar(texto, chave_otp)
        
        # Hill
        hill_resultado = hill.criptografar(texto, 'HILL')
        
        # RSA
        rsa_temp = RSACipher()
        rsa_temp.gerar_chaves()
        rsa_resultado = rsa_temp.criptografar(texto)
        
        return jsonify({
            'sucesso': True,
            'texto_original': texto,
            'resultados': {
                'cesar': {
                    'cifrado': cesar_resultado,
                    'chave': 3,
                    'seguranca': 'Muito Baixa ⭐'
                },
                'vigenere': {
                    'cifrado': vigenere_resultado,
                    'chave': 'KEY',
                    'seguranca': 'Baixa ⭐⭐'
                },
                'otp': {
                    'cifrado': str(otp_resultado['cifrado_decimal']),
                    'chave': chave_otp,
                    'seguranca': 'Inquebrável ⭐⭐⭐⭐⭐'
                },
                'hill': {
                    'cifrado': hill_resultado['texto_cifrado'],
                    'chave': 'HILL',
                    'seguranca': 'Média ⭐⭐⭐'
                },
                'rsa': {
                    'cifrado': str(rsa_resultado[:3]) + '...',
                    'chave_publica': f"({rsa_temp.chave_publica}, {rsa_temp.n})",
                    'seguranca': 'Muito Alta ⭐⭐⭐⭐⭐'
                }
            }
        })
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': str(e)
        }), 400

if __name__ == '__main__':
    print("\n" + "=" * 70)
    print("🔐 SISTEMA WEB DE CRIPTOGRAFIA")
    print("=" * 70)
    print("\n📡 Servidor iniciando...")
    print("🌐 Acesse: http://localhost:5000")
    print("\n💡 Pressione Ctrl+C para parar o servidor\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
