#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MCP Server - GraphDB Alternativo (JSON + SQLite) para Pandorha
Substituto do Neo4j - Sem dependências externas
"""

import json
import sys
from pathlib import Path
from datetime import datetime

GRAPH_PATH = "/mnt/data/openclaw/workspace/.openclaw/workspace/pandorha/graph_world.json"

# Estrutura do grafo
graph_data = {
    "nodes": {},  # {id: {type, properties}}
    "relationships": []  # [{from, to, type, properties}]
}

def load_graph():
    """Carrega grafo do arquivo JSON"""
    global graph_data
    try:
        if Path(GRAPH_PATH).exists():
            with open(GRAPH_PATH, 'r', encoding='utf-8') as f:
                graph_data = json.load(f)
            print(f"✓ Grafo carregado: {len(graph_data['nodes'])} nós, {len(graph_data['relationships'])} relações")
        else:
            print("ℹ Criando novo grafo...")
            save_graph()
    except Exception as e:
        print(f"⚠ Erro ao carregar grafo: {e}")

def save_graph():
    """Salva grafo no arquivo JSON"""
    try:
        with open(GRAPH_PATH, 'w', encoding='utf-8') as f:
            json.dump(graph_data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"⚠ Erro ao salvar grafo: {e}")

def create_node(node_id: str, node_type: str, properties: dict) -> dict:
    """Cria um nó no grafo"""
    node = {
        "id": node_id,
        "type": node_type,
        "properties": {
            **properties,
            "criado_em": datetime.now().isoformat()
        }
    }
    graph_data["nodes"][node_id] = node
    save_graph()
    return {"success": True, "node": node}

def create_relationship(from_id: str, to_id: str, rel_type: str, properties: dict = None) -> dict:
    """Cria uma relação entre nós"""
    if from_id not in graph_data["nodes"]:
        return {"error": f"Nó {from_id} não encontrado"}
    if to_id not in graph_data["nodes"]:
        return {"error": f"Nó {to_id} não encontrado"}
    
    rel = {
        "from": from_id,
        "to": to_id,
        "type": rel_type,
        "properties": properties or {},
        "criado_em": datetime.now().isoformat()
    }
    graph_data["relationships"].append(rel)
    save_graph()
    return {"success": True, "relationship": rel}

def query_nodes(node_type: str = None, properties: dict = None) -> dict:
    """Consulta nós do grafo"""
    results = []
    
    for node_id, node in graph_data["nodes"].items():
        # Filtra por tipo
        if node_type and node["type"] != node_type:
            continue
        
        # Filtra por propriedades
        if properties:
            match = True
            for key, value in properties.items():
                if node["properties"].get(key) != value:
                    match = False
                    break
            if not match:
                continue
        
        results.append(node)
    
    return {"nodes": results, "count": len(results)}

def query_relationships(from_id: str = None, to_id: str = None, rel_type: str = None) -> dict:
    """Consulta relações do grafo"""
    results = []
    
    for rel in graph_data["relationships"]:
        if from_id and rel["from"] != from_id:
            continue
        if to_id and rel["to"] != to_id:
            continue
        if rel_type and rel["type"] != rel_type:
            continue
        results.append(rel)
    
    return {"relationships": results, "count": len(results)}

def get_node_connections(node_id: str) -> dict:
    """Obtém todas as conexões de um nó"""
    connections = []
    
    # Conexões de saída
    for rel in graph_data["relationships"]:
        if rel["from"] == node_id:
            target = graph_data["nodes"].get(rel["to"], {})
            connections.append({
                "direction": "out",
                "type": rel["type"],
                "target": target,
                "properties": rel.get("properties", {})
            })
        elif rel["to"] == node_id:
            source = graph_data["nodes"].get(rel["from"], {})
            connections.append({
                "direction": "in",
                "type": rel["type"],
                "source": source,
                "properties": rel.get("properties", {})
            })
    
    return {"connections": connections, "count": len(connections)}

def delete_node(node_id: str) -> dict:
    """Remove um nó e suas relações"""
    if node_id not in graph_data["nodes"]:
        return {"error": f"Nó {node_id} não encontrado"}
    
    # Remove relações
    graph_data["relationships"] = [
        r for r in graph_data["relationships"] 
        if r["from"] != node_id and r["to"] != node_id
    ]
    
    # Remove nó
    del graph_data["nodes"][node_id]
    save_graph()
    
    return {"success": True, "deleted": node_id}

def handle_request(request: dict) -> dict:
    """Processa um request MCP"""
    method = request.get("method", "")
    params = request.get("params", {})
    
    if method == "tools/call":
        tool_name = params.get("name", "")
        arguments = params.get("arguments", {})
        
        if tool_name == "create_node":
            return {"result": create_node(
                node_id=arguments.get("node_id", f"node_{len(graph_data['nodes'])}"),
                node_type=arguments.get("node_type", "Generico"),
                properties=arguments.get("properties", {})
            )}
        
        elif tool_name == "create_relationship":
            return {"result": create_relationship(
                from_id=arguments.get("from_id", ""),
                to_id=arguments.get("to_id", ""),
                rel_type=arguments.get("rel_type", "RELACIONADO"),
                properties=arguments.get("properties", {})
            )}
        
        elif tool_name == "query_nodes":
            return {"result": query_nodes(
                node_type=arguments.get("node_type"),
                properties=arguments.get("properties", {})
            )}
        
        elif tool_name == "query_relationships":
            return {"result": query_relationships(
                from_id=arguments.get("from_id"),
                to_id=arguments.get("to_id"),
                rel_type=arguments.get("rel_type")
            )}
        
        elif tool_name == "get_node_connections":
            return {"result": get_node_connections(
                node_id=arguments.get("node_id", "")
            )}
        
        elif tool_name == "delete_node":
            return {"result": delete_node(
                node_id=arguments.get("node_id", "")
            )}
        
        elif tool_name == "search_nodes":
            # Busca por nome ou propriedade
            search_term = arguments.get("search", "").lower()
            results = []
            for node_id, node in graph_data["nodes"].items():
                if search_term in node_id.lower() or \
                   search_term in node.get("properties", {}).get("nome", "").lower():
                    results.append(node)
            return {"result": {"nodes": results, "count": len(results)}}
        
        else:
            return {"error": f"Tool não encontrado: {tool_name}"}
    
    return {"error": f"Method não suportado: {method}"}

def main():
    """Main loop do MCP"""
    print("🕸️  MCP Server GraphDB (JSON) - Pandorha")
    print("========================================")
    print("   Alternativa ao Neo4j - Sem serviços externos")
    print("")
    
    load_graph()
    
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
            
            print(json.dumps(response, ensure_ascii=False))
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
