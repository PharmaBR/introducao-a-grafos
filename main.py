def main():
    import networkx as nx
    import matplotlib.pyplot as plt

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

    # Criar o grafo
    G = nx.Graph()
    G.add_nodes_from(alunos)
    G.add_edges_from(amizades)

    # Desenhar o grafo
    plt.figure(figsize=(8,6))
    pos = nx.spring_layout(G, seed=42)  # disposição visual
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=2000,
        node_color="lightblue",
        font_size=12,
        font_weight="bold",
        edge_color="gray"
    )
    plt.title("Grafo de Relações de Amizade na Sala de Aula")
    plt.show()


if __name__ == "__main__":
    main()
