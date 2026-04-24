/**
 * Wesnoth Map Creator - Main
 * Controle principal da interface
 */

let wesnothMap = null;
let selectedTerrain = 'savana';

// Inicialização
document.addEventListener('DOMContentLoaded', () => {
    console.log('🗺️ Wesnoth Map Creator v2.0');
    
    // Criar renderizador
    wesnothMap = new WesnothRenderer('wesnoth-canvas', {
        cols: 10,
        rows: 5,
        tileSize: 64
    });
    
    // Setup dos botões de terreno
    setupTerrainButtons();
    
    // Renderizar legenda
    renderLegend();
    
    console.log('✅ Mapa Wesnoth inicializado!');
});

function setupTerrainButtons() {
    const buttons = document.querySelectorAll('.terrain-btn');
    
    buttons.forEach(btn => {
        btn.addEventListener('click', () => {
            // Remover seleção anterior
            buttons.forEach(b => b.classList.remove('selected'));
            
            // Selecionar novo
            btn.classList.add('selected');
            selectedTerrain = btn.dataset.terrain;
            
            if (wesnothMap) {
                wesnothMap.setTerrain(selectedTerrain);
            }
            
            console.log(`Terreno selecionado: ${selectedTerrain}`);
        });
    });
    
    // Selecionar primeiro por padrão
    if (buttons.length > 0) {
        buttons[0].classList.add('selected');
    }
}

function renderLegend() {
    const legendContent = document.getElementById('legend-content');
    
    const legendData = [
        { icon: '🏛️', name: 'Templo Éter', desc: 'Hex 01-10 - Ruínas antigas', color: '#D4AF37' },
        { icon: '🏰', name: 'Fortaleza', desc: 'Hex 11-20 - Estrutura militar', color: '#8B7355' },
        { icon: '⚔️', name: 'Campo de Batalha', desc: 'Hex 21-24 - Conflitos antigos', color: '#A8C686' },
        { icon: '🌴', name: 'Oásis da Sombra', desc: 'Hex 25 - Ponto inicial', color: '#7CB342' },
        { icon: '🌊', name: 'Rios do Céu', desc: 'Hex 26-30 - Água sagrada', color: '#5B9BD5' },
        { icon: '🏘️', name: 'Cidade Submersa', desc: 'Hex 31-40 - Ruínas afundadas', color: '#A0A0A0' },
        { icon: '💀', name: 'Necrópole', desc: 'Hex 41-50 - Terra dos mortos', color: '#4A4A4A' }
    ];
    
    legendContent.innerHTML = '';
    
    legendData.forEach(item => {
        const div = document.createElement('div');
        div.className = 'legend-item';
        div.innerHTML = `
            <div class="legend-icon">${item.icon}</div>
            <div class="legend-info">
                <div class="legend-name" style="color: ${item.color}">${item.name}</div>
                <div class="legend-desc">${item.desc}</div>
            </div>
        `;
        legendContent.appendChild(div);
    });
}

function generateWesnothMap() {
    if (wesnothMap) {
        wesnothMap.initMapData();
        wesnothMap.render();
        showNotification('✅ Mapa gerado com sucesso!', 'success');
    }
}

function downloadMap() {
    if (wesnothMap) {
        wesnothMap.downloadAsPNG('mapa_almar_wesnoth.png');
        showNotification('📥 Download iniciado!', 'success');
    }
}

function toggleGrid() {
    if (wesnothMap) {
        wesnothMap.toggleGrid();
    }
}

function showNotification(message, type = 'info') {
    // Criar notificação temporária
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 25px;
        background: ${type === 'success' ? '#2a9d8f' : '#e76f51'};
        color: white;
        border-radius: 8px;
        font-weight: bold;
        z-index: 1000;
        animation: slideIn 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Adicionar animações CSS
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from { transform: translateX(400px); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(400px); opacity: 0; }
    }
`;
document.head.appendChild(style);
