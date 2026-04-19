from pathlib import Path
import re

src = Path('c:/Users/Pichau/Desktop/mestre de rog openclaw/docs/pandorha_sistema/Pandorha_Sistema_Compilado.md')
dst_dir = Path('c:/Users/Pichau/Desktop/mestre de rog openclaw/docs/pandorha_sistema/sistema')
dst_dir.mkdir(parents=True, exist_ok=True)
text = src.read_text(encoding='utf-8')
lines = text.splitlines(keepends=True)
pattern = re.compile(r'^## Arquivo:\s*(.+?\\(.+))\s*$')
indices = []
for i, line in enumerate(lines):
    m = pattern.match(line)
    if m:
        filename = m.group(2).strip()
        indices.append((i, filename))
if not indices:
    raise SystemExit('Nenhum marcador de capítulo encontrado')

indices_with_end = [(indices[i][0], indices[i][1], indices[i+1][0]) for i in range(len(indices)-1)] + [(indices[-1][0], indices[-1][1], len(lines))]
created = []
for start, filename, end in indices_with_end:
    content = ''.join(lines[start:end])
    out = dst_dir / filename
    out.write_text(content, encoding='utf-8')
    created.append(out)

print(f'Criados {len(created)} arquivos:')
for p in created:
    print(p.name, p.stat().st_size)
