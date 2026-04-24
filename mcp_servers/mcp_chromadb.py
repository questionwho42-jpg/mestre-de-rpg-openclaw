#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MCP Server - ChromaDB para Pandorha
Servidor Model Context Protocol para banco vetorial
"""

import json
import sys
from pathlib import Path

try:
    import chromadb
    from sentence_transformers import SentenceTransformer
except ImportError:
    print("ERRO: ChromaDB não instalado. Execute: pip install chromadb sentence-transformers")
    sys.exit(1)

CHROMA_PATH = "/mnt/data/openclaw/workspace/.openclaw/workspace/chroma_pandorha"

# Inicializa cliente e modelo
client = chromadb.PersistentClient(path=CHROMA_PATH)
model = SentenceTransformer('all-MiniLM-L6-v2')

# Coleções do sistema
COLLECTIONS = {
    "pandorha_system_rules": "Regras do sistema Pandorha",
    "pandorha_bestiario": "Criaturas e monstros",
    "pandorha_magias": "Feitiços e magia",
    "pandorha_lore": "História e lore do mundo"
}

def handle_request(request: dict) -> dict:
    """Processa um request MCP"""
    method = request.get("method", "")
    params = request.get("params", {})
    
    if method == "tools/call":
        tool_name = params.get("name", "")
        arguments = params.get("arguments", {})
        
        if tool_name == "query_chromadb":
            collection_name = arguments.get("collection", "pandorha_system_rules")
            query_text = arguments.get("query", "")
            n_results = arguments.get("n_results", 5)
            
            try:
                collection = client.get_collection(name=collection_name)
                
                # Gera embeddings
                query_embedding = model.encode([query_text])[0]
                
                # Consulta
                results = collection.query(
                    query_embeddings=[query_embedding.tolist()],
                    n_results=n_results
                )
                
                return {
                    "result": {
                        "collection": collection_name,
                        "results": [
                            {
                                "id": ids[i],
                                "metadata": metadatas[i] if metadatas else {},
                                "distance": distances[i] if distances else None,
                                "document": documents[i]
                            }
                            for i in range(len(results.get('ids', [[]])[0]))
                        ]
                    }
                }
            except Exception as e:
                return {"error": f"Erro na consulta: {str(e)}"}
        
        elif tool_name == "add_to_chromadb":
            collection_name = arguments.get("collection", "pandorha_system_rules")
            documents = arguments.get("documents", [])
            metadatas = arguments.get("metadatas", [{}]*len(documents))
            ids = arguments.get("ids", [f"doc_{i}" for i in range(len(documents))])
            
            try:
                collection = client.get_or_create_collection(name=collection_name)
                
                # Gera embeddings
                embeddings = model.encode(documents).tolist()
                
                # Adiciona
                collection.add(
                    ids=ids,
                    documents=documents,
                    metadatas=metadatas,
                    embeddings=embeddings
                )
                
                return {"result": {"added": len(documents), "collection": collection_name}}
            except Exception as e:
                return {"error": f"Erro ao adicionar: {str(e)}"}
        
        elif tool_name == "list_collections":
            return {"result": {"collections": list(COLLECTIONS.keys())}}
        
        else:
            return {"error": f"Tool não encontrado: {tool_name}"}
    
    return {"error": f"Method não suportado: {method}"}

def main():
    """Main loop do MCP"""
    print("🔵 MCP Server ChromaDB - Pandorha")
    print("================================")
    
    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
            
            request = json.loads(line)
            result = handle_request(request)
            
            response = {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "result": result
            }
            
            print(json.dumps(response))
            sys.stdout.flush()
            
        except json.JSONDecodeError:
            continue
        except Exception as e:
            response = {
                "jsonrpc": "2.0",
                "id": request.get("id") if 'request' in locals() else None,
                "error": {"code": -32000, "message": str(e)}
            }
            print(json.dumps(response))
            sys.stdout.flush()

if __name__ == "__main__":
    main()
