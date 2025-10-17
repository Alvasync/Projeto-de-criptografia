// Hill Cipher
document.addEventListener('DOMContentLoaded', function() {
    const formCriptografar = document.getElementById('formCriptografar');
    const formDescriptografar = document.getElementById('formDescriptografar');

    // Criptografar
    formCriptografar.addEventListener('submit', async function(e) {
        e.preventDefault();

        const texto = document.getElementById('textoPlano').value;
        const chave = document.getElementById('chave').value;

        if (!texto || !chave) {
            mostrarAlerta('Preencha todos os campos!', 'warning', 'resultadoCriptografar');
            return;
        }

        if (chave.length !== 4) {
            mostrarAlerta('A chave deve ter exatamente 4 letras!', 'warning', 'resultadoCriptografar');
            return;
        }

        try {
            // Validar chave antes de criptografar
            const valida = await fetch('/api/hill/validar-chave', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ chave: chave })
            });

            const validaData = await valida.json();
            if (!validaData.sucesso || !validaData.invertivel) {
                mostrarAlerta('Chave inválida: ' + (validaData.erro || 'não invertível'), 'warning', 'resultadoCriptografar');
                return;
            }

            mostrarCarregando('resultadoCriptografar');

            const response = await fetch('/api/hill/criptografar', {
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
                // Save metadata to localStorage so we can reconstruct spaces on decrypt
                try {
                    if (resultado.texto_cifrado && data.resultado.espacos !== undefined && data.resultado.original_length !== undefined) {
                        const key = 'hill_meta_' + resultado.texto_cifrado;
                        const meta = { espacos: data.resultado.espacos, original_length: data.resultado.original_length };
                        localStorage.setItem(key, JSON.stringify(meta));
                    }
                } catch (e) {
                    // ignore storage errors
                }
                let html = '<div class="alert alert-success">';
                html += '<h5><i class="fas fa-check-circle"></i> Texto Criptografado!</h5>';
                html += `<p><strong>Texto Original:</strong> ${resultado.texto_original}</p>`;
                html += `<p><strong>Chave:</strong> ${resultado.chave}</p>`;
                html += '<hr>';
                
                // Mostrar matriz da chave
                html += '<h6>Matriz da Chave:</h6>';
                html += '<div class="text-center mb-3">';
                html += '<code class="bg-light p-3 d-inline-block">';
                const matriz = resultado.matriz_chave;
                html += `K = [${matriz[0][0]}  ${matriz[0][1]}]<br>`;
                html += `    [${matriz[1][0]}  ${matriz[1][1]}]`;
                html += '</code>';
                html += '</div>';

                // Resultado
                html += `<h4 class="text-center mt-4">Texto Cifrado: <span class="text-primary">${resultado.texto_cifrado}</span></h4>`;
                
                // Detalhes do processo
                if (resultado.detalhes_blocos && resultado.detalhes_blocos.length > 0) {
                    html += '<hr>';
                    html += '<h6>Processo de Criptografia:</h6>';
                    html += '<div class="accordion" id="detalhesAccordion">';
                    
                    resultado.detalhes_blocos.forEach((bloco, index) => {
                        html += `<div class="accordion-item">`;
                        html += `<h2 class="accordion-header" id="heading${index}">`;
                        html += `<button class="accordion-button ${index > 0 ? 'collapsed' : ''}" type="button" data-bs-toggle="collapse" data-bs-target="#collapse${index}">`;
                        html += `Bloco ${index + 1}: "${bloco.bloco_original}" → "${bloco.bloco_cifrado}"`;
                        html += `</button></h2>`;
                        html += `<div id="collapse${index}" class="accordion-collapse collapse ${index === 0 ? 'show' : ''}" data-bs-parent="#detalhesAccordion">`;
                        html += `<div class="accordion-body">`;
                        html += `<p><strong>Texto:</strong> ${bloco.bloco_original} = [${bloco.vetor_texto.join(', ')}]</p>`;
                        html += '<p><strong>Multiplicação:</strong></p>';
                        html += '<div class="text-center mb-2">';
                        html += '<code class="bg-light p-2 d-inline-block">';
                        html += `[${matriz[0][0]}  ${matriz[0][1]}]   [${bloco.vetor_texto[0]}]   [${bloco.vetor_resultado[0]}]<br>`;
                        html += `[${matriz[1][0]}  ${matriz[1][1]}] × [${bloco.vetor_texto[1]}] = [${bloco.vetor_resultado[1]}] (mod 26)`;
                        html += '</code>';
                        html += '</div>';
                        html += `<p><strong>Resultado:</strong> [${bloco.vetor_resultado.join(', ')}] → "${bloco.bloco_cifrado}"</p>`;
                        html += `</div></div></div>`;
                    });
                    
                    html += '</div>';
                }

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

        const textoCifrado = document.getElementById('textoCifrado').value;
        const chave = document.getElementById('chaveDescriptografar').value;

        if (!textoCifrado || !chave) {
            mostrarAlerta('Preencha todos os campos!', 'warning', 'resultadoDescriptografar');
            return;
        }

        if (chave.length !== 4) {
            mostrarAlerta('A chave deve ter exatamente 4 letras!', 'warning', 'resultadoDescriptografar');
            return;
        }

        try {
            // Validar chave antes de descriptografar
            const valida = await fetch('/api/hill/validar-chave', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ chave: chave })
            });

            const validaData = await valida.json();
            if (!validaData.sucesso || !validaData.invertivel) {
                mostrarAlerta('Chave inválida: ' + (validaData.erro || 'não invertível'), 'warning', 'resultadoDescriptografar');
                return;
            }

            mostrarCarregando('resultadoDescriptografar');

            // Attach metadata (if available from a previous encryption) so server can reconstruct spaces
            let body = { texto_cifrado: textoCifrado, chave: chave };
            try {
                const meta = localStorage.getItem('hill_meta_' + textoCifrado);
                if (meta) {
                    const parsed = JSON.parse(meta);
                    if (parsed && parsed.espacos !== undefined && parsed.original_length !== undefined) {
                        body.espacos = parsed.espacos;
                        body.original_length = parsed.original_length;
                    }
                }
            } catch (e) {
                // ignore
            }

            const response = await fetch('/api/hill/descriptografar', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(body)
            });

            const data = await response.json();

            if (data.sucesso) {
                const resultado = data.resultado;
                let html = '<div class="alert alert-success">';
                html += '<h5><i class="fas fa-unlock"></i> Texto Descriptografado!</h5>';
                html += `<p><strong>Texto Cifrado:</strong> ${resultado.texto_cifrado}</p>`;
                html += `<p><strong>Chave:</strong> ${resultado.chave}</p>`;
                html += '<hr>';
                
                // Mostrar matriz inversa
                html += '<h6>Matriz Inversa (para descriptografia):</h6>';
                html += '<div class="text-center mb-3">';
                html += '<code class="bg-light p-3 d-inline-block">';
                const matrizInv = resultado.matriz_inversa;
                html += `K⁻¹ = [${matrizInv[0][0]}  ${matrizInv[0][1]}]<br>`;
                html += `      [${matrizInv[1][0]}  ${matrizInv[1][1]}] (mod 26)`;
                html += '</code>';
                html += '</div>';

                // Prefer reconstructed spaced text if available
                const textoExibicao = resultado.texto_original_com_espacos || resultado.texto_original || '';
                html += `<h4 class="text-center mt-4">Texto Original: <span class="text-primary">${textoExibicao}</span></h4>`;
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
