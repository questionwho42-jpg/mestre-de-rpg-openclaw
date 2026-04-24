class LLMIntegration {
    constructor(apiEndpoint = '/api') {
        this.apiEndpoint = apiEndpoint;
    }
    
    async generateMap(prompt) {
        const response = await fetch(`${this.apiEndpoint}/llm/generate`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ prompt })
        });
        return await response.json();
    }
    
    async exportMarkdown(mapaId) {
        const response = await fetch(`${this.apiEndpoint}/export/markdown`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ mapa_id: mapaId })
        });
        return await response.json();
    }
}

async function generateWithLLM() {
    const prompt = document.getElementById('llm-prompt').value;
    
    if (!prompt || prompt.trim() === '') {
        showStatus('⚠️ Por favor, digite um prompt', 'error');
        return;
    }
    
    const button = event.target;
    const originalText = button.textContent;
    button.textContent = '⏳ Gerando...';
    button.disabled = true;
    
    showStatus('🤖 IA está criando seu mapa...', 'success');
    
    try {
        const llm = new LLMIntegration();
        const result = await llm.generateMap(prompt);
        
        if (result.success) {
            showStatus(`✅ Mapa criado com ${result.hexagonos_count} hexágonos!`, 'success');
            window.currentMapId = result.mapa_id;
            setTimeout(() => loadCurrentMap(), 500);
        } else {
            showStatus(`❌ Erro: ${result.error || 'Erro desconhecido'}`, 'error');
        }
    } catch (error) {
        console.error('Erro:', error);
        showStatus('❌ Erro de conexão com a IA', 'error');
    } finally {
        button.textContent = originalText;
        button.disabled = false;
    }
}

function useExample() {
    const example = "Crie um mapa de savana com 50 hexágonos. Templo éter no norte (hex 1-10), fortaleza no nordeste (11-20), oásis no centro (25), rios no centro-sul (26-30), cidade submersa no sul (31-40), necrópole no sudoeste (41-50). Use cores distintas para cada terreno.";
    document.getElementById('llm-prompt').value = example;
    showStatus('📝 Exemplo carregado! Clique em "Gerar Mapa"', 'success');
}

async function loadCurrentMap() {
    if (!window.currentMapId) return;
    
    try {
        const response = await fetch(`/api/mapas/${window.currentMapId}`);
        const data = await response.json();
        
        if (data.success) {
            const grid = new HexGrid('hex-canvas', {
                rows: data.mapa.tamanho_y,
                cols: data.mapa.tamanho_x,
                hexSize: 25
            });
            
            grid.loadHexagons(data.hexagonos);
            window.currentGrid = grid;
            
            showStatus(`🗺️ Mapa "${data.mapa.nome}" carregado`, 'success');
        }
    } catch (error) {
        console.error('Erro:', error);
        showStatus('❌ Erro ao carregar mapa', 'error');
    }
}

async function loadMaps() {
    try {
        const response = await fetch('/api/mapas');
        const data = await response.json();
        
        if (data.success && data.mapas.length > 0) {
            const list = document.getElementById('saved-maps-list');
            list.innerHTML = '';
            
            data.mapas.forEach(mapa => {
                const card = document.createElement('div');
                card.className = 'map-card';
                card.innerHTML = `
                    <h3>${mapa.nome}</h3>
                    <p>${mapa.descricao || 'Sem descrição'}</p>
                    <p class="meta">${mapa.tamanho_x}x${mapa.tamanho_y} • ${new Date(mapa.criacao).toLocaleDateString('pt-BR')}</p>
                `;
                card.onclick = () => {
                    window.currentMapId = mapa.id;
                    loadCurrentMap();
                    showStatus(`📂 Mapa "${mapa.nome}" carregado`, 'success');
                };
                list.appendChild(card);
            });
            
            document.getElementById('saved-maps-panel').scrollIntoView({ behavior: 'smooth' });
        } else {
            showStatus('📭 Nenhum mapa salvo ainda', 'success');
        }
    } catch (error) {
        console.error('Erro:', error);
        showStatus('❌ Erro ao carregar lista', 'error');
    }
}

async function createNewMap() {
    window.currentMapId = null;
    if (window.currentGrid) {
        window.currentGrid = null;
    }
    document.getElementById('hex-canvas').innerHTML = '';
    document.getElementById('hex-selection').textContent = 'Nenhum';
    showStatus('📄 Pronto para criar novo mapa', 'success');
}

async function exportMarkdown() {
    if (!window.currentMapId) {
        showStatus('⚠️ Nenhum mapa carregado', 'error');
        return;
    }
    
    try {
        const llm = new LLMIntegration();
        const result = await llm.exportMarkdown(window.currentMapId);
        
        if (result.success) {
            const blob = new Blob([result.markdown], { type: 'text/markdown' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `mapa_${window.currentMapId}.md`;
            a.click();
            URL.revokeObjectURL(url);
            showStatus('📥 Markdown exportado!', 'success');
        }
    } catch (error) {
        console.error('Erro:', error);
        showStatus('❌ Erro ao exportar', 'error');
    }
}

function showStatus(message, type) {
    const status = document.getElementById('llm-status');
    status.textContent = message;
    status.className = `status ${type}`;
    
    setTimeout(() => {
        status.className = 'status';
    }, 5000);
}
