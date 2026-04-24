// Funções utilitárias para o Pandorha Map Creator

function renderLegend() {
    const legendContent = document.getElementById('legend-content');
    
    const terrains = {
        'savana': { color: '#D2B48C', icon: '🏜️', name: 'Savana' },
        'templo': { color: '#DAA520', icon: '🏛️', name: 'Templo' },
        'fortaleza': { color: '#8B4513', icon: '🏰', name: 'Fortaleza' },
        'campo': { color: '#9ACD32', icon: '⚔️', name: 'Campo' },
        'rios': { color: '#4169E1', icon: '🌊', name: 'Rios' },
        'cidade': { color: '#20B2AA', icon: '🏛️', name: 'Cidade' },
        'necropole': { color: '#696969', icon: '💀', name: 'Necrópole' },
        'oasis': { color: '#32CD32', icon: '🌴', name: 'Oásis' }
    };
    
    legendContent.innerHTML = '';
    
    Object.entries(terrains).forEach(([key, value]) => {
        const item = document.createElement('div');
        item.className = 'legend-item';
        item.innerHTML = `
            <div class="legend-color" style="background-color: ${value.color}"></div>
            <span class="legend-text">${value.icon} ${value.name}</span>
        `;
        legendContent.appendChild(item);
    });
}

function downloadFile(content, filename, mimeType) {
    const blob = new Blob([content], { type: mimeType });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    URL.revokeObjectURL(url);
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('pt-BR', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showStatus('📋 Copiado para área de transferência!', 'success');
    }).catch(err => {
        console.error('Erro ao copiar:', err);
        showStatus('❌ Erro ao copiar', 'error');
    });
}

// Inicialização
document.addEventListener('DOMContentLoaded', () => {
    renderLegend();
    
    // Atalhos de teclado
    document.addEventListener('keydown', (e) => {
        // Ctrl+S = Salvar hex atual
        if (e.ctrlKey && e.key === 's') {
            e.preventDefault();
            if (window.currentGrid && window.currentGrid.selectedHex) {
                window.currentGrid.updateSelectedHex();
            }
        }
        
        // Ctrl+E = Exportar
        if (e.ctrlKey && e.key === 'e') {
            e.preventDefault();
            exportMarkdown();
        }
        
        // Ctrl+N = Novo mapa
        if (e.ctrlKey && e.key === 'n') {
            e.preventDefault();
            createNewMap();
        }
    });
});

console.log('🗺️ Pandorha Map Creator carregado!');
