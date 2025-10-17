// Função para criptografar com César
async function criptografar() {
    const texto = document.getElementById('textoOriginal').value;
    const chave = parseInt(document.getElementById('chaveEncrypt').value);
    
    if (!texto) {
        mostrarErro('resultadoCripto', 'Por favor, digite um texto!');
        return;
    }
    
    try {
        const response = await fetch('/api/cesar/criptografar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ texto, chave })
        });
        
        const data = await response.json();
        
        if (data.sucesso) {
            document.getElementById('resultadoCripto').innerHTML = `
                <div class="alert alert-success fade-in">
                    <h5><i class="fas fa-check-circle"></i> Criptografia Realizada!</h5>
                    <div class="result-box">
                        <strong>Texto Original:</strong>
                        <div class="result-text">${data.texto_original}</div>
                    </div>
                    <div class="result-box mt-2">
                        <strong>Texto Criptografado:</strong>
                        <div class="result-text text-primary"><strong>${data.resultado}</strong></div>
                    </div>
                    <small class="text-muted">Chave usada: ${data.chave}</small>
                </div>
            `;
            
            // Preencher campo de descriptografia
            document.getElementById('textoCifrado').value = data.resultado;
        } else {
            mostrarErro('resultadoCripto', data.erro);
        }
    } catch (error) {
        mostrarErro('resultadoCripto', 'Erro ao conectar com o servidor!');
    }
}

// Função para descriptografar com César
async function descriptografar() {
    const texto = document.getElementById('textoCifrado').value;
    const chave = parseInt(document.getElementById('chaveDecrypt').value);
    
    if (!texto) {
        mostrarErro('resultadoDecripto', 'Por favor, digite um texto cifrado!');
        return;
    }
    
    try {
        const response = await fetch('/api/cesar/descriptografar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ texto, chave })
        });
        
        const data = await response.json();
        
        if (data.sucesso) {
            document.getElementById('resultadoDecripto').innerHTML = `
                <div class="alert alert-success fade-in">
                    <h5><i class="fas fa-unlock"></i> Descriptografia Realizada!</h5>
                    <div class="result-box">
                        <strong>Texto Cifrado:</strong>
                        <div class="result-text">${data.texto_cifrado}</div>
                    </div>
                    <div class="result-box mt-2">
                        <strong>Texto Original:</strong>
                        <div class="result-text text-success"><strong>${data.resultado}</strong></div>
                    </div>
                    <small class="text-muted">Chave usada: ${data.chave}</small>
                </div>
            `;
        } else {
            mostrarErro('resultadoDecripto', data.erro);
        }
    } catch (error) {
        mostrarErro('resultadoDecripto', 'Erro ao conectar com o servidor!');
    }
}

// Função para ataque de força bruta
async function forcaBruta() {
    const texto = document.getElementById('textoAtaque').value;
    
    if (!texto) {
        mostrarErro('resultadoAtaque', 'Por favor, digite um texto para atacar!');
        return;
    }
    
    // Mostrar loading
    document.getElementById('resultadoAtaque').innerHTML = `
        <div class="text-center">
            <div class="spinner-border text-danger" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <p class="mt-2">Testando todas as 26 chaves possíveis...</p>
        </div>
    `;
    
    try {
        const response = await fetch('/api/cesar/forca-bruta', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ texto })
        });
        
        const data = await response.json();
        
        if (data.sucesso) {
            let html = `
                <div class="alert alert-warning fade-in">
                    <h5><i class="fas fa-bomb"></i> Ataque de Força Bruta Completo!</h5>
                    <p>Testadas todas as 26 chaves possíveis. Procure pela mensagem que faz sentido:</p>
                    <div class="result-box" style="max-height: 400px; overflow-y: auto;">
            `;
            
            data.resultados.forEach((resultado, index) => {
                html += `<div class="mb-1"><code>${resultado}</code></div>`;
            });
            
            html += `
                    </div>
                    <div class="alert alert-danger mt-3 mb-0">
                        <i class="fas fa-exclamation-triangle"></i> 
                        <strong>Por isso César é insegura!</strong> 
                        Apenas 26 possibilidades tornam a cifra facilmente quebrada.
                    </div>
                </div>
            `;
            
            document.getElementById('resultadoAtaque').innerHTML = html;
        } else {
            mostrarErro('resultadoAtaque', data.erro);
        }
    } catch (error) {
        mostrarErro('resultadoAtaque', 'Erro ao conectar com o servidor!');
    }
}

// Função auxiliar para mostrar erros
function mostrarErro(elementId, mensagem) {
    document.getElementById(elementId).innerHTML = `
        <div class="alert alert-danger fade-in">
            <i class="fas fa-exclamation-circle"></i> <strong>Erro:</strong> ${mensagem}
        </div>
    `;
}
