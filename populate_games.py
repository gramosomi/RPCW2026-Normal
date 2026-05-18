import json


ttl_content = """@prefix : <http://www.di.uminho.pt/rpcw2026/A100835#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xml: <http://www.w3.org/XML/1998/namespace> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@base <http://www.di.uminho.pt/rpcw2026/A100835> .

<http://www.di.uminho.pt/rpcw2026/A100835> rdf:type owl:Ontology .

### Classes
:Game rdf:type owl:Class .
:Designer rdf:type owl:Class .
:Publisher rdf:type owl:Class .
:Mechanic rdf:type owl:Class .
:Award rdf:type owl:Class .

### Object Properties
:hasDesigner rdf:type owl:ObjectProperty ; owl:inverseOf :designedGame .
:designedGame rdf:type owl:ObjectProperty .
:hasPublisher rdf:type owl:ObjectProperty ; owl:inverseOf :publishedGame .
:publishedGame rdf:type owl:ObjectProperty .
:hasMechanic rdf:type owl:ObjectProperty ; owl:inverseOf :usedInGame .
:usedInGame rdf:type owl:ObjectProperty .
:wonAward rdf:type owl:ObjectProperty ; owl:inverseOf :wonByGame .
:wonByGame rdf:type owl:ObjectProperty .

### Data Properties
:name rdf:type owl:DatatypeProperty ; rdfs:range xsd:string .
:category rdf:type owl:DatatypeProperty ; rdfs:range xsd:string .
:minPlayers rdf:type owl:DatatypeProperty ; rdfs:range xsd:integer .
:maxPlayers rdf:type owl:DatatypeProperty ; rdfs:range xsd:integer .
:playingTimeMinutes rdf:type owl:DatatypeProperty ; rdfs:range xsd:integer .
:descriptionEN rdf:type owl:DatatypeProperty ; rdfs:range xsd:string .
:country rdf:type owl:DatatypeProperty ; rdfs:range xsd:string .
:year rdf:type owl:DatatypeProperty ; rdfs:range xsd:integer .

### Individuals
"""

def format_str(val):
    return json.dumps(val)

# Jogos
with open('jogos.json', 'r', encoding='utf-8') as f:
    for game in json.load(f):
        ttl_content += f"\n:{game['id']} rdf:type owl:NamedIndividual , :Game ;\n" \
                       f"    :name {format_str(game['name'])} ;\n" \
                       f"    :category {format_str(game['category'])} ;\n" \
                       f"    :minPlayers {game['minPlayers']} ;\n" \
                       f"    :maxPlayers {game['maxPlayers']} ;\n" \
                       f"    :playingTimeMinutes {game['playingTimeMinutes']} ;\n" \
                       f"    :descriptionEN {format_str(game['descriptionEN'])} .\n"

# (Designers)
with open('autores.json', 'r', encoding='utf-8') as f:
    for d in json.load(f):
        ttl_content += f"\n:{d['id']} rdf:type owl:NamedIndividual , :Designer ;\n" \
                       f"    :name {format_str(d['name'])}"
        games = d.get('designedGames', [])
        if games:
            ttl_content += f" ;\n    :designedGame " + ", ".join([f":{g}" for g in games])
        ttl_content += " .\n"

# (Publishers)
with open('editoras.json', 'r', encoding='utf-8') as f:
    for p in json.load(f):
        ttl_content += f"\n:{p['id']} rdf:type owl:NamedIndividual , :Publisher ;\n" \
                       f"    :name {format_str(p['name'])} ;\n" \
                       f"    :country {format_str(p['country'])}"
        games = p.get('publishedGames', [])
        if games:
            ttl_content += f" ;\n    :publishedGame " + ", ".join([f":{g}" for g in games])
        ttl_content += " .\n"

# (Mechanics)
with open('mecanicas.json', 'r', encoding='utf-8') as f:
    for m in json.load(f):
        ttl_content += f"\n:{m['id']} rdf:type owl:NamedIndividual , :Mechanic ;\n" \
                       f"    :name {format_str(m['name'])}"
        games = m.get('usedInGames', [])
        if games:
            ttl_content += f" ;\n    :usedInGame " + ", ".join([f":{g}" for g in games])
        ttl_content += " .\n"

# (Awards)
with open('premios.json', 'r', encoding='utf-8') as f:
    for a in json.load(f):
        ttl_content += f"\n:{a['id']} rdf:type owl:NamedIndividual , :Award ;\n" \
                       f"    :name {format_str(a['name'])} ;\n" \
                       f"    :year {a['year']} ;\n" \
                       f"    :wonByGame :{a['wonByGame']} .\n"

with open('boardgames_ind.ttl', 'w', encoding='utf-8') as f:
    f.write(ttl_content)

print("Ontologia gerada e povoada com sucesso em 'boardgames_ind.ttl'!")