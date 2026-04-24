#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MCP Server - Neo4j (GraphDB) para Pandorha
Servidor Model Context Protocol para banco de grafos
"""

import json
import sys

try:
    from neo4j import GraphDatabase
except ImportError:
    print("ERRO: Neo4j Driver não instalado. Execute: pip install neo4j")
    sys.exit(1)

# Configurações
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "neo4j"  # Mude isso!
NEO4J_DATABASE = "pandorha_world"

try:
    driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    driver.verify_connectivity()
    print("✓ Conectado ao Neo4j")
except Exception as e:
    print(f"⚠ Não foi possível conectar ao Neo4j: {e}")
    print("  Certifique-se de que o Neo4j está rodando.")
    driver = None

def handle_request(request: dict) -> dict:
    """Processa um request MCP"""
    if not driver:
        return {"error": "Neo4j não disponível"}
    
    method = request.get("method", "")
    params = request.get("params", {})
    
    if method == "tools/call":
        tool_name = params.get("name", "")
        arguments = params.get("arguments", {})
        
        with driver.session(database=NEO4J_DATABASE) as session:
            if tool_name == "query_graph":
                cypher = arguments.get("cypher", "")
                try:
                    result = session.run(cypher)
                    records = list(result)
                    return {"result": {"records": [dict(record) for record in records]}}
                except Exception as e:
                    return {"error": f"Erro na query: {str(e)}"}
            
            elif tool_name == "create_npc":
                nome = arguments.get("nome", "NPC")
                status = arguments.get("status", "Vivo")
                tipo = arguments.get("tipo", "Generico")
                
                cypher = """
                CREATE (n:NPC {
                    nome: $nome,
                    status: $status,
                    tipo: $tipo,
                    criado_em: datetime()
                })
                RETURN n
                """
                
                result = session.run(cypher, nome=nome, status=status, tipo=tipo)
                return {"result": {"created": True, "npc": dict(result.single())}}
            
            elif tool_name == "create_faccao":
                nome = arguments.get("nome", "Facção")
                poder = arguments.get("poder", 1)
                alerta = arguments.get("alerta", 0)
                
                cypher = """
                CREATE (f:FACCAO {
                    nome: $nome,
                    poder: $poder,
                    alerta: $alerta,
                    criado_em: datetime()
                })
                RETURN f
                """
                
                result = session.run(cypher, nome=nome, poder=poder, alerta=alerta)
                return {"result": {"created": True, "faccao": dict(result.single())}}
            
            elif tool_name == "add_relationship":
                node1_uuid = arguments.get("node1_uuid", "")
                node2_uuid = arguments.get("node2_uuid", "")
                tipo = arguments.get("tipo", "ALIADO")
                
                cypher = """
                MATCH (n1), (n2)
                WHERE n1.uuid = $node1_uuid OR n1.nome = $node1_uuid
                WHERE n2.uuid = $node2_uuid OR n2.nome = $node2_uuid
                CREATE (n1)-[r:$tipo]->(n2)
                RETURN r
                """
                
                try:
                    result = session.run(cypher, node1_uuid=node1_uuid, node2_uuid=node2_uuid)
                    return {"result": {"created": True}}
                except Exception as e:
                    return {"error": f"Erro ao criar relação: {str(e)}"}
            
            elif tool_name == "search_nodes":
                label = arguments.get("label", "")
                properties = arguments.get("properties", {})
                
                cypher = """
                MATCH (n)
                WHERE ($label = "" OR labels(n)[0] = $label)
                """
                params = {"label": label}
                
                for prop, value in properties.items():
                    cypher += f" AND n.{prop} = ${prop}"
                    params[prop] = value
                
                cypher += " RETURN n LIMIT 20"
                
                result = session.run(cypher, **params)
                return {"result": {"nodes": [dict(record) for record in result]}}
            
            else:
                return {"error": f"Tool não encontrado: {tool_name}"}
    
    return {"error": f"Method não suportado: {method}"}

def main():
    """Main loop do MCP"""
    print("🕸️  MCP Server Neo4j - Pandorha")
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
