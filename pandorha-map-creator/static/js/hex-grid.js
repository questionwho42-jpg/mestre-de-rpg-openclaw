class HexGrid {
    constructor(containerId, config = {}) {
        this.container = document.getElementById(containerId);
        this.rows = config.rows || 5;
        this.cols = config.cols || 10;
        this.hexSize = config.hexSize || 25;
        this.hexagons = [];
        this.selectedHex = null;
        
        this.render();
    }
    
    render() {
        this.container.innerHTML = '';
        this.hexagons = [];
        
        const width = this.cols * this.hexSize * 1.75 + 40;
        const height = this.rows * this.hexSize * 1.5 + 40;
        
        const canvas = document.createElement('canvas');
        canvas.width = width;
        canvas.height = height;
        canvas.id = 'map-canvas';
        this.container.appendChild(canvas);
        
        this.ctx = canvas.getContext('2d');
        this.generateHexagons();
        this.draw();
        this.bindEvents();
    }
    
    generateHexagons() {
        for (let row = 0; row < this.rows; row++) {
            for (let col = 0; col < this.cols; col++) {
                const hex = {
                    row,
                    col,
                    terreno: 'savana',
                    faccao: 'neutro',
                    perigo: 30,
                    x: 0,
                    y: 0
                };
                
                const xOffset = row % 2 === 0 ? 0 : this.hexSize * 0.875;
                hex.x = col * this.hexSize * 1.75 + xOffset + this.hexSize;
                hex.y = row * this.hexSize * 1.5 + this.hexSize;
                
                this.hexagons.push(hex);
            }
        }
    }
    
    draw() {
        this.ctx.clearRect(0, 0, this.ctx.canvas.width, this.ctx.canvas.height);
        
        this.hexagons.forEach(hex => {
            this.drawHexagon(hex);
            this.drawNumber(hex);
        });
    }
    
    drawHexagon(hex) {
        this.ctx.beginPath();
        for (let i = 0; i < 6; i++) {
            const angle = (2 * Math.PI / 6) * i;
            const x = hex.x + this.hexSize * Math.cos(angle);
            const y = hex.y + this.hexSize * Math.sin(angle);
            if (i === 0) this.ctx.moveTo(x, y);
            else this.ctx.lineTo(x, y);
        }
        this.ctx.closePath();
        
        const terrainColors = {
            'savana': '#D2B48C',
            'templo': '#DAA520',
            'fortaleza': '#8B4513',
            'campo': '#9ACD32',
            'rios': '#4169E1',
            'cidade': '#20B2AA',
            'necropole': '#696969',
            'oasis': '#32CD32'
        };
        
        this.ctx.fillStyle = terrainColors[hex.terreno] || '#D2B48C';
        this.ctx.fill();
        this.ctx.strokeStyle = '#2C2C2C';
        this.ctx.lineWidth = 2;
        this.ctx.stroke();
        
        if (this.selectedHex && this.selectedHex.row === hex.row && this.selectedHex.col === hex.col) {
            this.ctx.strokeStyle = '#e76f51';
            this.ctx.lineWidth = 4;
            this.ctx.stroke();
        }
    }
    
    drawNumber(hex) {
        this.ctx.fillStyle = '#FFFFFF';
        this.ctx.font = 'bold 12px Arial';
        this.ctx.textAlign = 'center';
        this.ctx.textBaseline = 'middle';
        const hexNum = hex.row * this.cols + hex.col + 1;
        this.ctx.fillText(
            `${hexNum}`.padStart(2, '0'),
            hex.x,
            hex.y
        );
    }
    
    bindEvents() {
        const canvas = this.container.querySelector('canvas');
        canvas.addEventListener('click', (e) => {
            const rect = canvas.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            const hex = this.getHexAt(x, y);
            if (hex) {
                this.selectHex(hex);
            }
        });
    }
    
    getHexAt(x, y) {
        for (const hex of this.hexagons) {
            if (this.isPointInHex(x, y, hex)) {
                return hex;
            }
        }
        return null;
    }
    
    isPointInHex(x, y, hex) {
        const dx = x - hex.x;
        const dy = y - hex.y;
        const dist = Math.sqrt(dx * dx + dy * dy);
        return dist < this.hexSize * 0.85;
    }
    
    selectHex(hex) {
        this.selectedHex = hex;
        this.draw();
        this.updateEditForm();
    }
    
    updateEditForm() {
        if (!this.selectedHex) return;
        
        document.getElementById('hex-selection').textContent = 
            `Hex ${this.selectedHex.row * this.cols + this.selectedHex.col + 1}`;
        
        document.getElementById('hex-terreno').value = this.selectedHex.terreno;
        document.getElementById('hex-facao').value = this.selectedHex.faccao;
        document.getElementById('hex-perigo').value = this.selectedHex.perigo;
    }
    
    updateSelectedHex() {
        if (!this.selectedHex) return;
        
        this.selectedHex.terreno = document.getElementById('hex-terreno').value;
        this.selectedHex.faccao = document.getElementById('hex-facao').value;
        this.selectedHex.perigo = parseInt(document.getElementById('hex-perigo').value);
        
        this.draw();
        this.saveHexToDatabase();
    }
    
    async saveHexToDatabase() {
        if (!window.currentMapId) {
            alert('Nenhum mapa carregado. Crie um mapa primeiro!');
            return;
        }
        
        try {
            const response = await fetch('/api/hexagonos/update', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    mapa_id: window.currentMapId,
                    row: this.selectedHex.row,
                    col: this.selectedHex.col,
                    terreno: this.selectedHex.terreno,
                    faccao: this.selectedHex.faccao,
                    perigo: this.selectedHex.perigo
                })
            });
            const result = await response.json();
            
            if (result.success) {
                showStatus('Hex atualizado com sucesso!', 'success');
            } else {
                showStatus('Erro ao atualizar hex', 'error');
            }
        } catch (error) {
            console.error('Erro:', error);
            showStatus('Erro de conexão', 'error');
        }
    }
    
    loadHexagons(hexagonos) {
        hexagonos.forEach(hex => {
            const hexObj = this.hexagons.find(h => 
                h.row === hex.linha && h.col === hex.coluna
            );
            if (hexObj) {
                hexObj.terreno = hex.terreno;
                hexObj.faccao = hex.faccao;
                hexObj.perigo = hex.perigo;
            }
        });
        this.draw();
    }
}
