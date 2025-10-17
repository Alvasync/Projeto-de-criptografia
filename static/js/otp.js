// OTP - One Time Pad
document.addEventListener('DOMContentLoaded', function() {
    const formCriptografar = document.getElementById('formCriptografar');
    const formDescriptografar = document.getElementById('formDescriptografar');
    const btnGerarChave = document.getElementById('btnGerarChave');

    // Gerar chave aleatória
    btnGerarChave.addEventListener('click', async function() {
        const texto = document.getElementById('textoPlano').value;
        if (!texto) {
            mostrarAlerta('Digite um texto primeiro para gerar uma chave do tamanho correto!', 'warning', 'resultadoCriptografar');
            return;
        }

        try {
            const response = await fetch('/api/otp/gerar-chave', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    tamanho: texto.length
                })
            });

            const data = await response.json();

            if (data.sucesso) {
                document.getElementById('chave').value = data.chave;
                mostrarAlerta(`Chave aleatória gerada com ${data.tamanho} caracteres!`, 'success', 'resultadoCriptografar');
            } else {
                mostrarAlerta('Erro ao gerar chave: ' + data.erro, 'danger', 'resultadoCriptografar');
            }
        } catch (error) {
            mostrarAlerta('Erro ao gerar chave: ' + error.message, 'danger', 'resultadoCriptografar');
        }
    });

    // Criptografar
    formCriptografar.addEventListener('submit', async function(e) {
        e.preventDefault();

        const texto = document.getElementById('textoPlano').value;
        let chave = document.getElementById('chave').value;

        if (!texto) {
            mostrarAlerta('Digite um texto para criptografar!', 'warning', 'resultadoCriptografar');
            return;
        }

        // Gerar chave automaticamente se não fornecida
        if (!chave) {
            try {
                const response = await fetch('/api/otp/gerar-chave', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        tamanho: texto.length
                    })
                });

                const data = await response.json();
                if (data.sucesso) {
                    chave = data.chave;
                    document.getElementById('chave').value = chave;
                }
            } catch (error) {
                mostrarAlerta('Erro ao gerar chave: ' + error.message, 'danger', 'resultadoCriptografar');
                return;
            }
        }

        try {
            mostrarCarregando('resultadoCriptografar');

            const response = await fetch('/api/otp/criptografar', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    texto: texto,
                    chave: chave
                })
            });

            const data = await response.json();

            if (data.sucesso) {
                const resultado = data.resultado;
                let html = '<div class="alert alert-success">';
                html += '<h5><i class="fas fa-check-circle"></i> Texto Criptografado!</h5>';
                html += `<p><strong>Texto Original:</strong> ${resultado.texto_original}</p>`;
                html += `<p><strong>Chave Usada:</strong> ${resultado.chave}</p>`;
                html += '<hr>';
                html += '<h6>Resultado em Decimal:</h6>';
                html += `<p class="bg-light p-2 rounded"><code>${resultado.cifrado_decimal.join(', ')}</code></p>`;
                html += '<h6>Resultado em Binário:</h6>';
                let binario = resultado.cifrado_binario;
                if (Array.isArray(binario)) {
                    html += `<p class="bg-light p-2 rounded"><code>${binario.join(' ')}</code></p>`;
                } else {
                    html += `<p class="bg-light p-2 rounded"><code>${binario}</code></p>`;
                }
                html += '<hr>';
                html += '<h6>Detalhes do Processo XOR:</h6>';
                html += '<div class="table-responsive"><table class="table table-sm table-bordered">';
                html += '<thead><tr><th>Letra</th><th>ASCII</th><th>Binário</th><th>Chave</th><th>Chave Bin</th><th>XOR</th><th>Resultado</th></tr></thead>';
                html += '<tbody>';
                
                for (let i = 0; i < resultado.detalhes_xor.length; i++) {
                    const detalhe = resultado.detalhes_xor[i];
                    html += '<tr>';
                    html += `<td>${detalhe.letra}</td>`;
                    html += `<td>${detalhe.ascii}</td>`;
                    html += `<td>${detalhe.binario}</td>`;
                    html += `<td>${detalhe.chave_letra}</td>`;
                    html += `<td>${detalhe.chave_binario}</td>`;
                    html += `<td>${detalhe.xor_binario}</td>`;
                    html += `<td>${detalhe.resultado_decimal}</td>`;
                    html += '</tr>';
                }
                
                html += '</tbody></table></div>';
                html += '<div class="alert alert-warning mt-3">';
                html += '<i class="fas fa-exclamation-triangle"></i> <strong>Importante:</strong> Guarde a chave! Você precisará dela para descriptografar.';
                html += '</div>';
                html += '</div>';

                document.getElementById('resultadoCriptografar').innerHTML = html;
            } else {
                mostrarAlerta('Erro: ' + data.erro, 'danger', 'resultadoCriptografar');
            }
        } catch (error) {
            mostrarAlerta('Erro ao criptografar: ' + error.message, 'danger', 'resultadoCriptografar');
        }
    });

    // Descriptografar
    formDescriptografar.addEventListener('submit', async function(e) {
        e.preventDefault();

        const textoCifradoInput = document.getElementById('textoCifradoDecimal').value;
        const chave = document.getElementById('chaveDescriptografar').value;

        if (!textoCifradoInput || !chave) {
            mostrarAlerta('Preencha todos os campos!', 'warning', 'resultadoDescriptografar');
            return;
        }

        // Converter string de números para array
        const cifradoDecimal = textoCifradoInput
            .replace(/[\[\]]/g, '')
            .split(/[,\s]+/)
            .map(num => parseInt(num.trim()))
            .filter(num => !isNaN(num));

        if (cifradoDecimal.length === 0) {
            mostrarAlerta('Formato inválido! Use números separados por vírgula ou espaço.', 'warning', 'resultadoDescriptografar');
            return;
        }

        try {
            mostrarCarregando('resultadoDescriptografar');

            const response = await fetch('/api/otp/descriptografar', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    cifrado_decimal: cifradoDecimal,
                    chave: chave
                })
            });

            const data = await response.json();

            if (data.sucesso) {
                const resultado = data.resultado;
                let textoOriginal = resultado.texto_original || resultado.texto_descriptografado || '';
                let html = '<div class="alert alert-success">';
                html += '<h5><i class="fas fa-unlock"></i> Texto Descriptografado!</h5>';
                html += `<p><strong>Chave Usada:</strong> ${resultado.chave}</p>`;
                html += `<p><strong>Cifrado Decimal:</strong> ${resultado.cifrado_decimal.join(', ')}</p>`;
                html += '<hr>';
                html += `<h4 class="text-center mb-0">Texto Original: <span class="text-primary">${textoOriginal}</span></h4>`;
                html += '</div>';

                document.getElementById('resultadoDescriptografar').innerHTML = html;
            } else {
                mostrarAlerta('Erro: ' + data.erro, 'danger', 'resultadoDescriptografar');
            }
        } catch (error) {
            mostrarAlerta('Erro ao descriptografar: ' + error.message, 'danger', 'resultadoDescriptografar');
        }
    });

    function mostrarAlerta(mensagem, tipo, elementoId) {
        const html = `
            <div class="alert alert-${tipo} alert-dismissible fade show" role="alert">
                ${mensagem}
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
            </div>
        `;
        document.getElementById(elementoId).innerHTML = html;
    }

    function mostrarCarregando(elementoId) {
        const html = `
            <div class="alert alert-info">
                <div class="spinner-border spinner-border-sm me-2" role="status">
                    <span class="visually-hidden">Carregando...</span>
                </div>
                Processando...
            </div>
        `;
        document.getElementById(elementoId).innerHTML = html;
    }
});
