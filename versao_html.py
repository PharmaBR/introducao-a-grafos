from pyvis.network import Network

# Lista de alunos (nós do grafo)
alunos = ["Ana", "Bruno", "Carla", "Diego", "Eduardo", "Fernanda", "Gabriel"]

# Relações de amizade (arestas do grafo)
amizades = [
    ("Ana", "Bruno"),
    ("Ana", "Carla"),
    ("Bruno", "Diego"),
    ("Carla", "Fernanda"),
    ("Diego", "Eduardo"),
    ("Eduardo", "Fernanda"),
    ("Fernanda", "Gabriel"),
    ("Gabriel", "Ana"),
]

# Criar o grafo interativo

net = Network(height="750px", width="100%", bgcolor="#ffffff", font_color="black")
for a, b in amizades:
    net.add_node(a, label=a)
    net.add_node(b, label=b)
    net.add_edge(a, b)

net.write_html("amizades.html")
