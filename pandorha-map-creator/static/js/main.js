// Main.js - Ponto de entrada principal

// Variáveis globais
window.currentMapId = null;
window.currentGrid = null;

// Inicialização
document.addEventListener('DOMContentLoaded', () => {
    console.log('🗺️ Pandorha Map Creator v1.0');
    console.log('📡 API: /api');
    console.log('🤖 LLM: Integrado');
    
    // Renderizar legenda
    renderLegend();
    
    // Carregar lista de mapas salvos
    loadMaps();
    
    // Criar grid inicial (vazio)
    const initialGrid = new HexGrid('hex-canvas', {
        rows: 5,
        cols: 10,
        hexSize: 25
    });
    window.currentGrid = initialGrid;
    
    // Exibir dicas iniciais
    showWelcomeMessage();
});

function showWelcomeMessage() {
    const welcome = `
╔═══════════════════════════════════════════════════════════╗
║     🗺️  BEM-VINDO AO PANDORHA MAP CREATOR! 🗺️            ║
╠═══════════════════════════════════════════════════════════╣
║  ✨ Digite um prompt e clique em "Gerar Mapa"            ║
║  🖱️  Clique em um hexágono para editar                   ║
║  💾 Use Ctrl+S para salvar, Ctrl+E para exportar         ║
║  📂 Carregue mapas salvos a qualquer momento             ║
╚═══════════════════════════════════════════════════════════╝
    `;
    console.log(welcome);
}

// Expor funções globalmente
window.createNewMap = createNewMap;
window.loadMaps = loadMaps;
window.exportMarkdown = exportMarkdown;
window.generateWithLLM = generateWithLLM;
window.useExample = useExample;
window.updateSelectedHex = () => {
    if (window.currentGrid) {
        window.currentGrid.updateSelectedHex();
    }
};
