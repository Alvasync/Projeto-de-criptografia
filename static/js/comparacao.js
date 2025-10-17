// Função para comparar todas as cifras
async function compararTodas() {
    const texto = document.getElementById('textoComparacao').value;
    
    if (!texto) {
        mostrarErro('resultadoComparacao', 'Por favor, digite um texto para comparar!');
        return;
    }
    
    // Mostrar loading
    document.getElementById('resultadoComparacao').innerHTML = `
        <div class="text-center">
            <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <p class="mt-2">Processando com todas as cifras...</p>
        </div>
    `;
    
    try {
        const response = await fetch('/api/comparar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ texto })
        });
        
        const data = await response.json();
        
        if (data.sucesso) {
            const resultados = data.resultados;
            
            document.getElementById('resultadoComparacao').innerHTML = `
                <div class="alert alert-primary fade-in">
                    <h5 class="text-center mb-4">
                        <i class="fas fa-balance-scale"></i> Resultados da Comparação
                    </h5>
                    
                    <div class="result-box bg-white mb-3">
                        <h6><i class="fas fa-file-alt"></i> Texto Original:</h6>
                        <div class="result-text text-dark"><strong>${data.texto_original}</strong></div>
                    </div>
                    
                    <div class="row mt-4">
                        <!-- César -->
                        <div class="col-md-4 mb-3">
                            <div class="card h-100 border-danger">
                                <div class="card-header bg-danger text-white">
                                    <h6 class="mb-0">
                                        <i class="fas fa-scroll"></i> Cifra de César
                                    </h6>
                                </div>
                                <div class="card-body">
                                    <p><strong>Chave:</strong> ${resultados.cesar.chave}</p>
                                    <div class="result-box">
                                        <strong>Resultado:</strong>
                                        <div class="result-text text-danger">
                                            ${resultados.cesar.cifrado}
                                        </div>
                                    </div>
                                    <div class="mt-3">
                                        <span class="badge bg-danger">${resultados.cesar.seguranca}</span>
                                    </div>
                                    <hr>
                                    <small class="text-muted">
                                        <i class="fas fa-info-circle"></i> 
                                        Apenas 26 possibilidades. 
                                        Facilmente quebrada por força bruta.
                                    </small>
                                </div>
                            </div>
                        </div>
                        
                        <!-- Vigenère -->
                        <div class="col-md-4 mb-3">
                            <div class="card h-100 border-warning">
                                <div class="card-header bg-warning text-dark">
                                    <h6 class="mb-0">
                                        <i class="fas fa-key"></i> Cifra de Vigenère
                                    </h6>
                                </div>
                                <div class="card-body">
                                    <p><strong>Chave:</strong> ${resultados.vigenere.chave}</p>
                                    <div class="result-box">
                                        <strong>Resultado:</strong>
                                        <div class="result-text text-warning">
                                            ${resultados.vigenere.cifrado}
                                        </div>
                                    </div>
                                    <div class="mt-3">
                                        <span class="badge bg-warning text-dark">${resultados.vigenere.seguranca}</span>
                                    </div>
                                    <hr>
                                    <small class="text-muted">
                                        <i class="fas fa-info-circle"></i> 
                                        Usa palavra-chave. 
                                        Mais segura que César, resiste à análise simples.
                                    </small>
                                </div>
                            </div>
                        </div>
                        
                        <!-- RSA -->
                        <div class="col-md-4 mb-3">
                            <div class="card h-100 border-success">
                                <div class="card-header bg-success text-white">
                                    <h6 class="mb-0">
                                        <i class="fas fa-lock"></i> Cifra RSA
                                    </h6>
                                </div>
                                <div class="card-body">
                                    <p><strong>Chave Pública:</strong><br>
                                    <small>${resultados.rsa.chave_publica}</small></p>
                                    <div class="result-box">
                                        <strong>Resultado:</strong>
                                        <div class="result-text text-success">
                                            <small>${resultados.rsa.cifrado}</small>
                                        </div>
                                    </div>
                                    <div class="mt-3">
                                        <span class="badge bg-success">${resultados.rsa.seguranca}</span>
                                    </div>
                                    <hr>
                                    <small class="text-muted">
                                        <i class="fas fa-info-circle"></i> 
                                        Criptografia moderna. 
                                        Base da segurança na internet (HTTPS).
                                    </small>
                                </div>
                            </div>
                        </div>
                    </div>
                    
                    <div class="alert alert-info mt-4 mb-0">
                        <h6><i class="fas fa-chart-line"></i> Análise Comparativa:</h6>
                        <ul class="mb-0">
                            <li><strong>César:</strong> Mesmo texto sempre produz mesma cifra. Padrões evidentes.</li>
                            <li><strong>Vigenère:</strong> Mesma letra pode ter cifras diferentes. Padrões mascarados.</li>
                            <li><strong>RSA:</strong> Usa matemática complexa. Chave pública/privada. Altamente seguro.</li>
                        </ul>
                    </div>
                </div>
            `;
        } else {
            mostrarErro('resultadoComparacao', data.erro);
        }
    } catch (error) {
        mostrarErro('resultadoComparacao', 'Erro ao conectar com o servidor!');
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
