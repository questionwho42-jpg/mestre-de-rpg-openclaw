/**
 * Wesnoth-Style Map Renderer
 * Renderiza tiles de pixel art estilo Battle for Wesnoth
 */

class WesnothRenderer {
    constructor(canvasId, config = {}) {
        this.canvas = document.getElementById(canvasId);
        this.ctx = this.canvas.getContext('2d');
        this.cols = config.cols || 10;
        this.rows = config.rows || 5;
        this.tileSize = config.tileSize || 64;
        this.gridVisible = true;
        this.selectedTerrain = 'savana';
        this.mapData = [];
        
        this.setupCanvas();
        this.initMapData();
        this.render();
        this.bindEvents();
    }
    
    setupCanvas() {
        this.canvas.width = this.cols * this.tileSize;
        this.canvas.height = this.rows * this.tileSize;
        this.canvas.style.width = `${this.cols * this.tileSize}px`;
        this.canvas.style.height = `${this.rows * this.tileSize}px`;
    }
    
    initMapData() {
        this.mapData = [];
        const terrainDistribution = this.getTerrainDistribution();
        
        for (let row = 0; row < this.rows; row++) {
            this.mapData[row] = [];
            for (let col = 0; col < this.cols; col++) {
                const hexNum = row * this.cols + col + 1;
                const terrain = terrainDistribution[hexNum] || 'savana';
                this.mapData[row][col] = {
                    terrain: terrain,
                    row: row,
                    col: col,
                    hexNum: hexNum
                };
            }
        }
    }
    
    getTerrainDistribution() {
        const dist = {};
        
        for (let row = 0; row < this.rows; row++) {
            for (let col = 0; col < this.cols; col++) {
                const hexNum = row * this.cols + col + 1;
                
                // Distribuição correta do cenário Almar
                if (row === 0) {
                    // Fileira 1 (topo): Hex 1-10 = TEMPLO
                    dist[hexNum] = 'templo';
                } else if (row === 1) {
                    // Fileira 2: Hex 11-20 = FORTALEZA
                    dist[hexNum] = 'fortaleza';
                } else if (row === 2 && col < 4) {
                    // Fileira 3, col 0-3: Hex 21-24 = CAMPO
                    dist[hexNum] = 'campo';
                } else if (row === 2 && col === 4) {
                    // Fileira 3, col 4: Hex 25 = OÁSIS (CENTRO)
                    dist[hexNum] = 'oasis';
                } else if (row === 2 && col >= 5) {
                    // Fileira 3, col 5-9: Hex 26-30 = RIOS
                    dist[hexNum] = 'rios';
                } else if (row === 3) {
                    // Fileira 4: Hex 31-40 = CIDADE SUBMERSA
                    dist[hexNum] = 'cidade';
                } else if (row === 4) {
                    // Fileira 5 (baixo): Hex 41-50 = NECRÓPOLE
                    dist[hexNum] = 'necropole';
                } else {
                    dist[hexNum] = 'savana';
                }
            }
        }
        
        return dist;
    }
    
    render() {
        this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
        
        // Renderizar cada tile
        for (let row = 0; row < this.rows; row++) {
            for (let col = 0; col < this.cols; col++) {
                const tile = this.mapData[row][col];
                this.drawTile(tile);
            }
        }
        
        // Renderizar grade (opcional)
        if (this.gridVisible) {
            this.drawGrid();
        }
        
        // Renderizar números dos hexágonos
        this.drawHexNumbers();
    }
    
    drawTile(tile) {
        const x = tile.col * this.tileSize;
        const y = tile.row * this.tileSize;
        const terrain = tile.terrain;
        
        // Cores base dos terrenos
        const colors = {
            'savana': { base: '#C4D67A', detail: '#A8C686', shadow: '#8BA86A' },
            'templo': { base: '#D4AF37', detail: '#F4C430', shadow: '#B8941F' },
            'fortaleza': { base: '#8B7355', detail: '#A08060', shadow: '#6B5344' },
            'campo': { base: '#A8C686', detail: '#C4D67A', shadow: '#8BA86A' },
            'rios': { base: '#5B9BD5', detail: '#7CB3E8', shadow: '#3A7BB8' },
            'cidade': { base: '#A0A0A0', detail: '#B0B0B0', shadow: '#808080' },
            'necropole': { base: '#4A4A4A', detail: '#5A5A5A', shadow: '#3A3A3A' },
            'oasis': { base: '#7CB342', detail: '#8BC34A', shadow: '#558B2F' },
            'montanha': { base: '#D3D3D3', detail: '#E0E0E0', shadow: '#A0A0A0' },
            'floresta': { base: '#228B22', detail: '#32CD32', shadow: '#006400' }
        };
        
        const color = colors[terrain] || colors['savana'];
        
        // Desenhar tile base (hexágono estilizado)
        this.drawHexTile(x, y, this.tileSize, color);
        
        // Adicionar detalhes do terreno
        this.drawTerrainDetails(x, y, terrain);
    }
    
    drawHexTile(x, y, size, colors) {
        const ctx = this.ctx;
        const padding = 2;
        
        // Criar hexágono (6 lados)
        const cx = x + size / 2;
        const cy = y + size / 2;
        const radius = size / 2 - padding;
        
        ctx.beginPath();
        for (let i = 0; i < 6; i++) {
            const angle = (Math.PI / 3) * i - Math.PI / 6;
            const hx = cx + radius * Math.cos(angle);
            const hy = cy + radius * Math.sin(angle);
            if (i === 0) ctx.moveTo(hx, hy);
            else ctx.lineTo(hx, hy);
        }
        ctx.closePath();
        
        // Preencher com gradiente
        const gradient = ctx.createRadialGradient(cx, cy, 0, cx, cy, radius);
        gradient.addColorStop(0, colors.detail);
        gradient.addColorStop(1, colors.base);
        ctx.fillStyle = gradient;
        ctx.fill();
        
        // Borda
        ctx.strokeStyle = '#2C2C2C';
        ctx.lineWidth = 2;
        ctx.stroke();
        
        // Sombra interna (efeito 3D)
        ctx.strokeStyle = colors.shadow;
        ctx.lineWidth = 1;
        ctx.stroke();
    }
    
    drawTerrainDetails(x, y, terrain) {
        const ctx = this.ctx;
        const cx = x + this.tileSize / 2;
        const cy = y + this.tileSize / 2;
        
        ctx.font = '24px Arial';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        
        // Ícones por terreno
        const icons = {
            'savana': '🌾',
            'templo': '🏛️',
            'fortaleza': '🏰',
            'campo': '⚔️',
            'rios': '🌊',
            'cidade': '🏘️',
            'necropole': '💀',
            'oasis': '🌴',
            'montanha': '⛰️',
            'floresta': '🌲'
        };
        
        const icon = icons[terrain] || '🌾';
        
        // Sombra do ícone
        ctx.fillStyle = 'rgba(0, 0, 0, 0.5)';
        ctx.fillText(icon, cx + 2, cy + 2);
        
        // Ícone principal
        ctx.fillStyle = '#FFFFFF';
        ctx.fillText(icon, cx, cy);
    }
    
    drawGrid() {
        const ctx = this.ctx;
        ctx.strokeStyle = 'rgba(44, 44, 44, 0.3)';
        ctx.lineWidth = 1;
        
        for (let row = 0; row <= this.rows; row++) {
            const y = row * this.tileSize;
            ctx.beginPath();
            ctx.moveTo(0, y);
            ctx.lineTo(this.canvas.width, y);
            ctx.stroke();
        }
        
        for (let col = 0; col <= this.cols; col++) {
            const x = col * this.tileSize;
            ctx.beginPath();
            ctx.moveTo(x, 0);
            ctx.lineTo(x, this.canvas.height);
            ctx.stroke();
        }
    }
    
    drawHexNumbers() {
        const ctx = this.ctx;
        ctx.font = 'bold 11px Arial';
        ctx.fillStyle = '#FFFFFF';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'top';
        
        for (let row = 0; row < this.rows; row++) {
            for (let col = 0; col < this.cols; col++) {
                const tile = this.mapData[row][col];
                const x = col * this.tileSize + this.tileSize / 2;
                const y = row * this.tileSize + 5;
                
                // Fundo do número
                ctx.fillStyle = 'rgba(0, 0, 0, 0.6)';
                ctx.beginPath();
                ctx.arc(x, y + 8, 10, 0, Math.PI * 2);
                ctx.fill();
                
                // Número
                ctx.fillStyle = '#FFFFFF';
                ctx.fillText(`${tile.hexNum}`, x, y + 4);
            }
        }
    }
    
    bindEvents() {
        this.canvas.addEventListener('click', (e) => {
            const rect = this.canvas.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            const col = Math.floor(x / this.tileSize);
            const row = Math.floor(y / this.tileSize);
            
            if (row >= 0 && row < this.rows && col >= 0 && col < this.cols) {
                this.mapData[row][col].terrain = this.selectedTerrain;
                this.render();
            }
        });
    }
    
    setTerrain(terrain) {
        this.selectedTerrain = terrain;
    }
    
    toggleGrid() {
        this.gridVisible = !this.gridVisible;
        this.render();
    }
    
    downloadAsPNG(filename = 'mapa_wesnoth.png') {
        const link = document.createElement('a');
        link.download = filename;
        link.href = this.canvas.toDataURL('image/png');
        link.click();
    }
    
    getMapData() {
        return this.mapData.map(row => row.map(tile => ({...tile})));
    }
}
