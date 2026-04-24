#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Teste de Instalação do ChromaDB
Verifica se o ChromaDB foi instalado corretamente
"""

import sys
import os

print("=" * 60)
print("🧪 TESTE DO CHROMADB")
print("=" * 60)

# Testar import
try:
    import chromadb
    print("✓ ChromaDB importado com sucesso")
except ImportError as e:
    print(f"✗ ERRO ao importar ChromaDB: {e}")
    sys.exit(1)

# Testar sentence-transformers
try:
    from sentence_transformers import SentenceTransformer
    print("✓ Sentence Transformers importado com sucesso")
except ImportError as e:
    print(f"✗ ERRO ao importar Sentence Transformers: {e}")
    sys.exit(1)

# Testar criação de cliente
try:
    chroma_path = "/mnt/data/openclaw/workspace/.openclaw/workspace/chroma_pandorha"
    os.makedirs(chroma_path, exist_ok=True)
    
    client = chromadb.PersistentClient(path=chroma_path)
    print(f"✓ Cliente ChromaDB criado em: {chroma_path}")
except Exception as e:
    print(f"✗ ERRO ao criar cliente: {e}")
    sys.exit(1)

# Testar criação de coleção
try:
    collection = client.get_or_create_collection(
        name="test_collection",
        metadata={"description": "Coleção de teste"}
    )
    print(f"✓ Coleção de teste criada: {collection.name}")
except Exception as e:
    print(f"✗ ERRO ao criar coleção: {e}")
    sys.exit(1)

# Testar adição de documento
try:
    collection.add(
        documents=["Este é um documento de teste do sistema Pandorha."],
        metadatas=[{"source": "teste"}],
        ids=["test_1"]
    )
    print("✓ Documento de teste adicionado")
except Exception as e:
    print(f"✗ ERRO ao adicionar documento: {e}")
    sys.exit(1)

# Testar consulta
try:
    results = collection.query(
        query_texts=["documento de teste"],
        n_results=1
    )
    print(f"✓ Consulta realizada: {len(results['ids'][0])} resultado(s)")
except Exception as e:
    print(f"✗ ERRO ao consultar: {e}")
    sys.exit(1)

# Limpar coleção de teste
try:
    client.delete_collection("test_collection")
    print("✓ Coleção de teste removida")
except Exception as e:
    print(f"⚠ Aviso ao remover coleção: {e}")

print("")
print("=" * 60)
print("✅ CHROMADB FUNCIONANDO PERFEITAMENTE!")
print("=" * 60)
print("")
print("Próximo passo: Executar scripts/setup_chromadb_collections.py")
print("para criar as coleções do sistema Pandorha.")
