// Variáveis globais para armazenar dados cifrados
let mensagemCifrada = null;

// Função para gerar chaves RSA
async function gerarChaves() {
    // Mostrar loading
    document.getElementById('resultadoChaves').innerHTML = `
        <div class="text-center">
            <div class="spinner-border text-warning" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <p class="mt-2">Gerando par de chaves RSA...</p>
        </div>
    `;
    
    try {
        const response = await fetch('/api/rsa/gerar-chaves', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            }
        });
        
        const data = await response.json();
        
        if (data.sucesso) {
            document.getElementById('resultadoChaves').innerHTML = `
                <div class="alert alert-success fade-in">
                    <h5><i class="fas fa-check-circle"></i> Chaves Geradas com Sucesso!</h5>
                    
                    <div class="row mt-3">
                        <div class="col-md-6">
                            <div class="result-box border-primary">
                                <h6><i class="fas fa-globe text-primary"></i> Chave Pública</h6>
                                <p class="mb-1"><strong>e:</strong> <code>${data.chave_publica.e}</code></p>
                                <p class="mb-0"><strong>n:</strong> <code>${data.chave_publica.n}</code></p>
                                <small class="text-muted">Pode ser compartilhada</small>
                            </div>
                        </div>
                        <div class="col-md-6">
                            <div class="result-box border-danger">
                                <h6><i class="fas fa-user-lock text-danger"></i> Chave Privada</h6>
                                <p class="mb-1"><strong>d:</strong> <code>${data.chave_privada.d}</code></p>
                                <p class="mb-0"><strong>n:</strong> <code>${data.chave_privada.n}</code></p>
                                <small class="text-muted">Mantenha em segredo!</small>
                            </div>
                        </div>
                    </div>
                    
                    <div class="alert alert-info mt-3 mb-0">
                        <i class="fas fa-lightbulb"></i> 
                        <strong>Atenção:</strong> Guarde estas chaves! Você precisará delas para criptografar e descriptografar.
                    </div>
                </div>
            `;
            
            // Limpar resultados anteriores
            document.getElementById('resultadoCriptoRSA').innerHTML = '';
            document.getElementById('resultadoDecriptoRSA').innerHTML = '';
            mensagemCifrada = null;
        } else {
            mostrarErro('resultadoChaves', data.erro);
        }
    } catch (error) {
        mostrarErro('resultadoChaves', 'Erro ao conectar com o servidor!');
    }
}

// Função para criptografar com RSA
async function criptografarRSA() {
    const texto = document.getElementById('textoOriginalRSA').value;
    
    if (!texto) {
        mostrarErro('resultadoCriptoRSA', 'Por favor, digite uma mensagem!');
        return;
    }
    
    // Mostrar loading
    document.getElementById('resultadoCriptoRSA').innerHTML = `
        <div class="text-center">
            <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <p class="mt-2">Criptografando com chave pública...</p>
        </div>
    `;
    
    try {
        const response = await fetch('/api/rsa/criptografar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ texto })
        });
        
        const data = await response.json();
        
        if (data.sucesso) {
            mensagemCifrada = data.resultado;
            
            // Mostrar apenas primeiros números se muito longo
            const resultadoVisual = data.resultado.length > 5 
                ? `[${data.resultado.slice(0, 5).join(', ')}, ...]` 
                : `[${data.resultado.join(', ')}]`;
            
            document.getElementById('resultadoCriptoRSA').innerHTML = `
                <div class="alert alert-success fade-in">
                    <h5><i class="fas fa-lock"></i> Mensagem Criptografada!</h5>
                    <div class="result-box">
                        <strong>Mensagem Original:</strong>
                        <div class="result-text">${data.texto_original}</div>
                    </div>
                    <div class="result-box mt-2">
                        <strong>Mensagem Criptografada (números):</strong>
                        <div class="result-text text-primary"><small>${resultadoVisual}</small></div>
                    </div>
                    <div class="alert alert-info mt-3 mb-0">
                        <i class="fas fa-info-circle"></i> 
                        Cada caractere foi convertido em um número grande. 
                        Total de números: <strong>${data.resultado.length}</strong>
                    </div>
                </div>
            `;
            
            // Limpar resultado anterior de descriptografia
            document.getElementById('resultadoDecriptoRSA').innerHTML = '';
        } else {
            mostrarErro('resultadoCriptoRSA', data.erro);
        }
    } catch (error) {
        mostrarErro('resultadoCriptoRSA', 'Erro ao conectar com o servidor!');
    }
}

// Função para descriptografar com RSA
async function descriptografarRSA() {
    if (!mensagemCifrada) {
        mostrarErro('resultadoDecriptoRSA', 'Primeiro criptografe uma mensagem!');
        return;
    }
    
    // Mostrar loading
    document.getElementById('resultadoDecriptoRSA').innerHTML = `
        <div class="text-center">
            <div class="spinner-border text-success" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <p class="mt-2">Descriptografando com chave privada...</p>
        </div>
    `;
    
    try {
        const response = await fetch('/api/rsa/descriptografar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ cifrado: mensagemCifrada })
        });
        
        const data = await response.json();
        
        if (data.sucesso) {
            document.getElementById('resultadoDecriptoRSA').innerHTML = `
                <div class="alert alert-success fade-in">
                    <h5><i class="fas fa-unlock"></i> Mensagem Descriptografada!</h5>
                    <div class="result-box">
                        <strong>Mensagem Original Recuperada:</strong>
                        <div class="result-text text-success"><strong>${data.resultado}</strong></div>
                    </div>
                    <div class="alert alert-success mt-3 mb-0">
                        <i class="fas fa-check-circle"></i> 
                        <strong>Sucesso!</strong> A mensagem foi descriptografada corretamente usando a chave privada.
                    </div>
                </div>
            `;
        } else {
            mostrarErro('resultadoDecriptoRSA', data.erro);
        }
    } catch (error) {
        mostrarErro('resultadoDecriptoRSA', 'Erro ao conectar com o servidor!');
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
