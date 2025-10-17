// Função para criptografar com Vigenère
async function criptografarVigenere() {
    const texto = document.getElementById('textoOriginalVig').value;
    const chave = document.getElementById('chaveEncryptVig').value;
    
    if (!texto) {
        mostrarErro('resultadoCriptoVig', 'Por favor, digite um texto!');
        return;
    }
    
    if (!chave) {
        mostrarErro('resultadoCriptoVig', 'Por favor, digite uma palavra-chave!');
        return;
    }
    
    try {
        const response = await fetch('/api/vigenere/criptografar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ texto, chave })
        });
        
        const data = await response.json();
        
        if (data.sucesso) {
            document.getElementById('resultadoCriptoVig').innerHTML = `
                <div class="alert alert-success fade-in">
                    <h5><i class="fas fa-check-circle"></i> Criptografia Vigenère Realizada!</h5>
                    <div class="result-box">
                        <strong>Texto Original:</strong>
                        <div class="result-text">${data.texto_original}</div>
                    </div>
                    <div class="result-box mt-2">
                        <strong>Texto Criptografado:</strong>
                        <div class="result-text text-primary"><strong>${data.resultado}</strong></div>
                    </div>
                    <small class="text-muted">Palavra-chave: ${data.chave}</small>
                    <div class="alert alert-info mt-3 mb-0">
                        <i class="fas fa-info-circle"></i> 
                        Observe que a mesma letra pode ter cifras diferentes dependendo da posição!
                    </div>
                </div>
            `;
            
            // Preencher campo de descriptografia
            document.getElementById('textoCifradoVig').value = data.resultado;
            document.getElementById('chaveDecryptVig').value = chave;
        } else {
            mostrarErro('resultadoCriptoVig', data.erro);
        }
    } catch (error) {
        mostrarErro('resultadoCriptoVig', 'Erro ao conectar com o servidor!');
    }
}

// Função para descriptografar com Vigenère
async function descriptografarVigenere() {
    const texto = document.getElementById('textoCifradoVig').value;
    const chave = document.getElementById('chaveDecryptVig').value;
    
    if (!texto) {
        mostrarErro('resultadoDecriptoVig', 'Por favor, digite um texto cifrado!');
        return;
    }
    
    if (!chave) {
        mostrarErro('resultadoDecriptoVig', 'Por favor, digite a palavra-chave!');
        return;
    }
    
    try {
        const response = await fetch('/api/vigenere/descriptografar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ texto, chave })
        });
        
        const data = await response.json();
        
        if (data.sucesso) {
            document.getElementById('resultadoDecriptoVig').innerHTML = `
                <div class="alert alert-success fade-in">
                    <h5><i class="fas fa-unlock"></i> Descriptografia Vigenère Realizada!</h5>
                    <div class="result-box">
                        <strong>Texto Cifrado:</strong>
                        <div class="result-text">${data.texto_cifrado}</div>
                    </div>
                    <div class="result-box mt-2">
                        <strong>Texto Original:</strong>
                        <div class="result-text text-success"><strong>${data.resultado}</strong></div>
                    </div>
                    <small class="text-muted">Palavra-chave: ${data.chave}</small>
                </div>
            `;
        } else {
            mostrarErro('resultadoDecriptoVig', data.erro);
        }
    } catch (error) {
        mostrarErro('resultadoDecriptoVig', 'Erro ao conectar com o servidor!');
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
